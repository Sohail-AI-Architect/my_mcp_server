# test.py
import requests

url = "http://127.0.0.1:8000/mcp/"

headers = {
    "Accept": "application/json,text/event-stream",
    "MCP-Protocol-Version": "2025-06-18",
    "Mcp-Session-Id": "85f609bb0b0d499ca6eb0566d7551f0b"
}

body = {
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
    "params": {}
}


res = requests.post(url, headers=headers, json=body)
print(f"Status Code: {res.status_code}")
result = res.text
print("Response:", result)

