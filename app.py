"""
D&D Market Scout — Flask backend that proxies DarkerDB API requests
to avoid CORS issues when running from a local browser.

Usage:
    pip install -r requirements.txt
    python app.py

Then open http://localhost:5000 in your browser.
"""

import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")

DARKERDB_BASE = "https://api.darkerdb.com/v1"
REQUEST_TIMEOUT = 15  # seconds


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/market")
def proxy_market():
    """Proxy GET requests to the DarkerDB /v1/market endpoint."""
    params = dict(request.args)
    try:
        resp = requests.get(
            f"{DARKERDB_BASE}/market",
            params=params,
            timeout=REQUEST_TIMEOUT,
        )
        data = resp.json()
        return jsonify(data), resp.status_code
    except requests.exceptions.Timeout:
        return jsonify({"error": "DarkerDB API timed out"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Could not connect to DarkerDB API"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/items")
def proxy_items():
    """Proxy GET requests to the DarkerDB /v1/items endpoint."""
    params = dict(request.args)
    try:
        resp = requests.get(
            f"{DARKERDB_BASE}/items",
            params=params,
            timeout=REQUEST_TIMEOUT,
        )
        data = resp.json()
        return jsonify(data), resp.status_code
    except requests.exceptions.Timeout:
        return jsonify({"error": "DarkerDB API timed out"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Could not connect to DarkerDB API"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/price-check")
def proxy_price_check():
    """Proxy GET requests to the DarkerDB /v1/price-check endpoint."""
    params = dict(request.args)
    try:
        resp = requests.get(
            f"{DARKERDB_BASE}/price-check",
            params=params,
            timeout=REQUEST_TIMEOUT,
        )
        data = resp.json()
        return jsonify(data), resp.status_code
    except requests.exceptions.Timeout:
        return jsonify({"error": "DarkerDB API timed out"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Could not connect to DarkerDB API"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("=" * 60)
    print("  D&D Market Scout — Starting on http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, port=5000)
