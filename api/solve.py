"""Password-protected Vercel function for the Chapter 1 solvers."""

from http.server import BaseHTTPRequestHandler
import base64
import hmac
import json
import os

from statistics_chapter1 import (
    coefficient_of_determination,
    correlation_from_regression,
    pearson_correlation,
    regression_coefficients_from_r,
    regression_x_on_y,
    regression_y_on_x,
    spearman_correlation,
)


def configured_credentials():
    username = os.environ.get("BETA_USERNAME") or os.environ.get("Username") or "student"
    password = os.environ.get("BETA_PASSWORD") or os.environ.get("Password") or ""
    return username, password


def authorized(header):
    username, password = configured_credentials()
    if not password or not header.startswith("Basic "):
        return False
    try:
        decoded = base64.b64decode(header[6:], validate=True).decode("utf-8")
        supplied_username, supplied_password = decoded.split(":", 1)
    except (ValueError, UnicodeDecodeError):
        return False
    return hmac.compare_digest(supplied_username, username) and hmac.compare_digest(
        supplied_password, password
    )


def solve(request):
    method = request.get("method")
    paired_methods = {
        "regression_y_on_x": regression_y_on_x,
        "regression_x_on_y": regression_x_on_y,
        "pearson_correlation": pearson_correlation,
        "spearman_correlation": spearman_correlation,
    }
    if method in paired_methods:
        result = paired_methods[method](request.get("x"), request.get("y"))
        if method.startswith("regression_"):
            intercept, slope = result
            return {"intercept": intercept, "slope": slope}
        return {"value": result}
    if method == "regression_coefficients_from_r":
        byx, bxy = regression_coefficients_from_r(
            request.get("r"), request.get("sx"), request.get("sy")
        )
        return {"b_yx": byx, "b_xy": bxy}
    if method == "correlation_from_regression":
        return {
            "value": correlation_from_regression(
                request.get("b_yx"), request.get("b_xy")
            )
        }
    if method == "coefficient_of_determination":
        return {"value": coefficient_of_determination(request.get("r"))}
    raise ValueError("Choose a listed calculation method.")


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        _username, password = configured_credentials()
        if not password:
            self.send_error(503, "Beta login is not configured.")
            return
        if not authorized(self.headers.get("Authorization", "")):
            self.send_response(401)
            self.send_header(
                "WWW-Authenticate",
                'Basic realm="Statistics Tutor Beta", charset="UTF-8"',
            )
            self.send_header("Content-Length", "0")
            self.send_header("Cache-Control", "private, no-store")
            self.end_headers()
            return

        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size <= 0 or size > 100_000:
                raise ValueError("Request must contain up to 100 KB of data.")
            request = json.loads(self.rfile.read(size))
            if not isinstance(request, dict):
                raise ValueError("Request must be a JSON object.")
            result = {"ok": True, "result": solve(request)}
            body = json.dumps(result, allow_nan=False).encode("utf-8")
            status = "200 OK"
        except (ValueError, TypeError, KeyError, json.JSONDecodeError, OverflowError) as error:
            body = json.dumps({"ok": False, "error": str(error)}).encode("utf-8")
            status = "400 Bad Request"

        self.send_response(int(status[:3]), status[4:])
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "private, no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        pass
