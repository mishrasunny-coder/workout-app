from flask import Flask, jsonify
import os
import re


CONFIG_LOCATION = os.environ.get("CONFIG_LOCATION", "/opt/config/application.properties")

def replace_env_vars(value):
    """Turn ${NAME} into the value of environment variable NAME."""

    def lookup(match):
        name = match.group(1)
        if name not in os.environ:
            raise RuntimeError(f"Environment variable {name} is not set (used in {CONFIG_LOCATION})")
        return os.environ[name]

    return re.sub(r"\$\{(\w+)\}", lookup, value)

def load_properties(path):
    """Read a key=value file. Skip blank lines and # comments."""
    props = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, value = line.split("=", 1)
            # props[key.strip()] = value.strip()
            props[key.strip()] = replace_env_vars(value.strip())
    return props


CONFIG = load_properties(CONFIG_LOCATION)
print(f"Loaded {len(CONFIG)} settings from {CONFIG_LOCATION}")
print(f"Database URL: {CONFIG['spring.datasource.url']}")
print(f"Database user: {CONFIG['spring.datasource.username']}")
print(f"Database password set: {bool(CONFIG['spring.datasource.password'])}")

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
