import os
import requests
import json
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# disable insecure request warnings (equivalent of curl -k)
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

url = "https://192.168.16.132:8834/scans/43bbe356-284a-beca-d580-baeff773453fba74c7f412aa50d1/history?exclude_rollover=true"

access_key = os.getenv("NESSUS_ACCESS_KEY")
secret_key = os.getenv("NESSUS_SECRET_KEY")

if not access_key or not secret_key:
    raise RuntimeError("Set NESSUS_ACCESS_KEY and NESSUS_SECRET_KEY environment variables.")

headers = {
    "X-ApiKeys": f"accessKey={access_key}; secretKey={secret_key}",
    "accept": "application/json",
}

resp = requests.get(url, headers=headers, verify=False)
#resp.raise_for_status()

# Save to JSON file
data = resp.json()
with open('249_history_scan_results.json', 'w') as f:
    json.dump(data, f, indent=4)

print("Response saved to scan_results.json")
# print(data)