# Access Log Report

An Apache-style access log is available at:

/app/access.log

Create:

/app/report.json

The JSON object must contain:

{
  "total_requests": integer,
  "unique_ips": integer,
  "top_path": string
}

Definitions:

1. total_requests
   Count all requests in the log.

2. unique_ips
   Count distinct client IP addresses.

3. top_path
   The request path appearing most often.

Success Criteria

1. report.json exists.
2. report.json is valid JSON.
3. total_requests is correct.
4. unique_ips is correct.
5. top_path is correct.