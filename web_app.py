from flask import Flask, jsonify

from motocare.bootstrap import App
from motocare.core.logging_setup import setup_logging

setup_logging()

app = Flask(__name__)

motocare = App()


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome everyone to MotoCare Management System",
        "status": "Running successfully"
    })


@app.route("/dashboard")
def dashboard():
    return jsonify(motocare.dashboard.metrics())


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)