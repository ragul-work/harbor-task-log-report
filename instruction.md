There is an access log at `/app/access.log`. Write a script that analyzes this traffic and writes a JSON summary report to `/app/report.json` with the following three metrics:
1. `total_requests` (integer): The total number of requests in the log file (expected: 6).
2. `unique_ips` (integer): The number of unique client IP addresses (expected: 3).
3. `top_path` (string): The most popular requested page path (expected: "/index.html").
