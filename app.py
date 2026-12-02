from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return "Full Body Workout App is running!"

@app.route("/actuator/health")
def health():
    return jsonify(status="UP")


@app.route("/actuator/health/readiness")
def readiness():
    return jsonify(status="UP")


@app.route("/actuator/health/liveness")
def liveness():
    return jsonify(status="UP")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
