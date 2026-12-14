# Python App Log Streaming to Logstash and Kibana Error Rate Dashboard

## Overview
This project configures a Python Flask application using `logstash-handler` to emit structured application and error logs over TCP/UDP to **Logstash**, forwards JSON-parsed events to **Elasticsearch**, and visualizes error levels, request counts, and error rates in **Kibana** via Docker Compose.

## Implementation Steps Covered
1. **Logstash Input & JSON Filter (`logstash/pipeline/logstash.conf`):** Configures TCP and UDP listeners on port `5000` with JSON parsing (`json_lines` / `json` filter) and daily index routing (`python-app-logs-%{+YYYY.MM.dd}`).
2. **Python App Structured Logging (`app.py`):** Integrates `logstash.TCPLogstashHandler` to emit structured `INFO`, `WARNING`, and `ERROR` logs with extra fields (`service`, `endpoint`, `status_code`, `log_type`).
3. **Docker Compose Orchestration (`docker-compose.yml`):** Defines `elasticsearch`, `logstash`, `kibana`, and `python-app` services so they can be started or restarted cleanly with `docker compose up -d --build`.
4. **Kibana Index Pattern & Error Rate Dashboard (`kibana/dashboard-guide.md`):** Documents creating the `python-app-logs-*` data view/index pattern and building a dashboard with error-level histograms, request counts, and error rate metrics.

## Run with Docker Compose
```bash
docker compose up -d --build
curl http://localhost:8000/work
