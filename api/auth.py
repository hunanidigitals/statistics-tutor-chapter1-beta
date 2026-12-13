"""Shared login and signed-session helpers for the beta API."""

from http.cookies import SimpleCookie
import hashlib
import hmac
import os
import time

COOKIE_NAME = "statistics_beta_session"
SESSION_SECONDS = 30 * 24 * 60 * 60


def configured_credentials():
    username = os.environ.get("BETA_USERNAME") or os.environ.get("Username") or "student"
    password = os.environ.get("BETA_PASSWORD") or os.environ.get("Password") or ""
    return username, password


def _signature(username, expiry, password):
    message = f"{username}:{expiry}".encode("utf-8")
    return hmac.new(password.encode("utf-8"), message, hashlib.sha256).hexdigest()


def make_session(username, password):
    expiry = int(time.time()) + SESSION_SECONDS
    return f"{expiry}.{_signature(username, expiry, password)}"


def valid_session(cookie_header):
    username, password = configured_credentials()
    if not password:
        return False
    try:
        cookie = SimpleCookie()
        cookie.load(cookie_header or "")
        token = cookie[COOKIE_NAME].value
        expiry_text, supplied_signature = token.split(".", 1)
        expiry = int(expiry_text)
    except (KeyError, ValueError):
        return False
    if expiry < int(time.time()) or expiry > int(time.time()) + SESSION_SECONDS + 60:
        return False
    expected = _signature(username, expiry, password)
    return hmac.compare_digest(supplied_signature, expected)
