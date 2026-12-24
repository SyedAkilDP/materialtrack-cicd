import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from app.validator import validate_inventory

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024


@app.get("/")
def home():
    return jsonify({
        "application": "MaterialTrack",
        "description": "Material Inventory Validation System",
    })


@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.get("/version")
def version():
    return jsonify({
        "commit": os.getenv("APP_VERSION", "local"),
        "build": os.getenv("APP_BUILD", "local"),
    })


@app.get("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.get("/sample")
def sample():
    path = Path(__file__).resolve().parent.parent
    with (path / "data" / "sample_inventory.json").open(
        encoding="utf-8-sig"
    ) as file:
        return jsonify(json.load(file))


@app.post("/validate")
def validate():
    records = request.get_json(silent=True)
    if not isinstance(records, list):
        return jsonify({
            "error": "Input must be a list of inventory records",
        }), 400
    if not all(isinstance(record, dict) for record in records):
        return jsonify({
            "error": "Each inventory record must be a JSON object",
        }), 400
    return jsonify(validate_inventory(records)), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003)
