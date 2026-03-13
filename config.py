import os
import subprocess
import json
from dotenv import load_dotenv

load_dotenv()

CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")

# get a fresh salesforce token from the CLI so it never expires
try:
    result = subprocess.run(
        ["sf.cmd", "org", "display", "--target-org", "dinagaranbusiness730@agentforce.com", "--json"],
        capture_output=True, text=True, timeout=15
    )
    data = json.loads(result.stdout)
    SALESFORCE_TOKEN = data["result"]["accessToken"]
    instance_url = data["result"]["instanceUrl"]
    SALESFORCE_BASE_URL = instance_url + "/services/data/v66.0"
except:
    # fallback to .env if the CLI doesn't work
    SALESFORCE_TOKEN = os.getenv("SALESFORCE_TOKEN")
    SALESFORCE_BASE_URL = os.getenv("SALESFORCE_BASE_URL")
