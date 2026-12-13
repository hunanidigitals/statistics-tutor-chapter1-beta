"""Start the dependency-free, localhost-only Chapter 1 beta."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import base64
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
from api.index import PAGE_HTML

BETA_USERNAME = os.environ.get("BETA_USERNAME") or os.environ.get("Username") or "student"
BETA_PASSWORD = os.environ.get("BETA_PASSWORD") or os.environ.get("Password") or ""


def solve(request):
    method = request.get("method")
    if method in ("regression_y_on_x", "regression_x_on_y", "pearson_correlation", "spearman_correlation"):
        x, y = request.get("x"), request.get("y")
        result = {
            "regression_y_on_x": lambda: regression_y_on_x(x, y),
            "regression_x_on_y": lambda: regression_x_on_y(x, y),
            "pearson_correlation": lambda: pearson_correlation(x, y),
            "spearman_correlation": lambda: spearman_correlation(x, y),
        }[method]()
        if method.startswith("regression_"):
            intercept, slope = result
            return {"intercept": intercept, "slope": slope}
        return {"value": result}
    if method == "regression_coefficients_from_r":
        byx, bxy = regression_coefficients_from_r(request.get("r"), request.get("sx"), request.get("sy"))
        return {"b_yx": byx, "b_xy": bxy}
    if method == "correlation_from_regression":
        return {"value": correlation_from_regression(request.get("b_yx"), request.get("b_xy"))}
    if method == "coefficient_of_determination":
        return {"value": coefficient_of_determination(request.get("r"))}
    raise ValueError("Choose a listed calculation method.")


class Handler(BaseHTTPRequestHandler):
    def authorized(self):
        if not BETA_PASSWORD:
            self.send_response(503)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return False
        expected = "Basic " + base64.b64encode(
            f"{BETA_USERNAME}:{BETA_PASSWORD}".encode()
        ).decode()
        if self.headers.get("Authorization") == expected:
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Statistics Tutor Beta"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def do_GET(self):
        if not self.authorized():
            return
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        data = PAGE_HTML
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if not self.authorized():
            return
        if self.path != "/api/solve":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > 100_000:
                raise ValueError("Request is too large.")
            request = json.loads(self.rfile.read(size))
            answer = solve(request)
            body = json.dumps({"ok": True, "result": answer}).encode()
            status = 200
        except (ValueError, TypeError, KeyError, json.JSONDecodeError, OverflowError) as error:
            body = json.dumps({"ok": False, "error": str(error)}).encode()
            status = 400
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        pass


if __name__ == "__main__":
    address = ("0.0.0.0", int(os.environ.get("PORT", "10000")))
    print(f"Chapter 1 beta listening on port {address[1]}")
    HTTPServer(address, Handler).serve_forever()
