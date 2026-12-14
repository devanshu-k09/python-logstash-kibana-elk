import logging
import os
import random
from flask import Flask, jsonify
import logstash

LOGSTASH_HOST = os.getenv("LOGSTASH_HOST", "logstash")
LOGSTASH_PORT = int(os.getenv("LOGSTASH_PORT", "5000"))
SERVICE_NAME = os.getenv("SERVICE_NAME", "python-logging-api")

logger = logging.getLogger(SERVICE_NAME)
logger.setLevel(logging.INFO)
logger.propagate = False

console_handler = logging.StreamHandler()
console_handler.setFormatter(
    logging.Formatter("%(asctime)s [%(levelname)s] %(name)s - %(message)s")
)
logger.addHandler(console_handler)

logstash_handler = logstash.TCPLogstashHandler(LOGSTASH_HOST, LOGSTASH_PORT, version=1)
logger.addHandler(logstash_handler)

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    logger.info(
        "Health check passed",
        extra={
            "service": SERVICE_NAME,
            "endpoint": "/health",
            "status_code": 200,
            "log_type": "health",
        },
    )
    return jsonify({"status": "ok"}), 200


@app.route("/work", methods=["GET"])
def work():
    roll = random.random()
    if roll < 0.25:
        logger.error(
            "Simulated downstream database timeout",
            extra={
                "service": SERVICE_NAME,
                "endpoint": "/work",
                "status_code": 500,
                "error_code": "DB_TIMEOUT",
                "log_type": "application_error",
            },
        )
        return jsonify({"status": "error", "error": "DB_TIMEOUT"}), 500

    if roll < 0.45:
        logger.warning(
            "High response latency detected",
            extra={
                "service": SERVICE_NAME,
                "endpoint": "/work",
                "status_code": 200,
                "latency_ms": 850,
                "log_type": "performance_warning",
            },
        )
        return jsonify({"status": "slow_ok", "latency_ms": 850}), 200

    logger.info(
        "Request processed successfully",
        extra={
            "service": SERVICE_NAME,
            "endpoint": "/work",
            "status_code": 200,
            "latency_ms": 45,
            "log_type": "request_success",
        },
    )
    return jsonify({"status": "success", "latency_ms": 45}), 200


if __name__ == "__main__":
    logger.info(
        "Starting Python app with Logstash TCP handler",
        extra={
            "service": SERVICE_NAME,
            "logstash_host": LOGSTASH_HOST,
            "logstash_port": LOGSTASH_PORT,
        },
    )
    app.run(host="0.0.0.0", port=8000)
