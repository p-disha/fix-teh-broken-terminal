An Apache-style access log is available at /app/access.log.

Parse the log and generate a JSON report.

Write the report to:

/app/report.json

Success criteria:

1. The output file is valid JSON.
2. The report contains a field named `total_requests` with the total number of log entries.
3. The report contains a field named `unique_ips` with the number of distinct client IP addresses.
4. The report contains a field named `top_path` with the most frequently requested request path.