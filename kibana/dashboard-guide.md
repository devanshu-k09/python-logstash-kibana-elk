# Kibana Index Pattern & Error Rate Dashboard Guide

## 1. Create Index Pattern / Data View
1. Open Kibana at `http://localhost:5601`.
2. Navigate to **Management -> Stack Management -> Data Views** (or **Index Patterns** in older versions).
3. Click **Create data view** and enter pattern `python-app-logs-*` with timestamp field `@timestamp`.

## 2. Build Error Rate & Request Count Visualizations
1. Go to **Analytics -> Visualize Library -> Create visualization**.
2. **Histogram of Error Levels:**
   - Choose a vertical bar / lens chart.
   - X-axis: Date Histogram on `@timestamp`.
   - Breakdown / Slices: Terms aggregation on `level` or `parsed_payload.log_type` (highlighting `ERROR`, `WARNING`, `INFO`).
3. **Request Counts & Error Rate:**
   - Add a **Count** metric for total requests.
   - Add a formula or filter ratio for error logs (`level : "ERROR"` or `parsed_payload.status_code >= 500`) divided by total events to monitor error rate over time.
4. Save and assemble both panels onto a **Dashboard** (`python-app-error-rates`).
