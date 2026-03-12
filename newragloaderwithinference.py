import os
import requests

# ---- Required env vars ----
os.environ["AICORE_BASE_URL"] = "https://api.ai.prod.us-east-1.aws.ml.hana.ondemand.com"
os.environ["AICORE_CLIENT_ID"] = "sb-3803b29c-957c-47af-97f4-ce34ea80ff7b!b191981|aicore!b164"
os.environ["AICORE_CLIENT_SECRET"] = "c6f474d3-0ebf-451f-96fc-37147e692e12$KC5HWzAW8NBe5RFOOEZy5EHSl3fzMTPQegb2MSO_0vA="
os.environ["AICORE_TOKEN_URL"] = "https://cvs-sap-di-test-xf4lf9cl.authentication.us10.hana.ondemand.com/oauth/token"
os.environ["AICORE_RESOURCE_GROUP"] = "default"

AICORE_BASE_URL = os.environ["AICORE_BASE_URL"]  # e.g., https://<your-aicore-domain>
AICORE_TOKEN_URL = os.environ["AICORE_TOKEN_URL"]  # XSUAA token URL (oauth/token)
AICORE_CLIENT_ID = os.environ["AICORE_CLIENT_ID"]
AICORE_CLIENT_SECRET = os.environ["AICORE_CLIENT_SECRET"]
AICORE_RESOURCE_GROUP = os.environ["AICORE_RESOURCE_GROUP"]  # e.g., "default"

print(AICORE_CLIENT_ID)

# 1) Get bearer token (client credentials)
token_resp = requests.post(
    AICORE_TOKEN_URL,
    data={"grant_type": "client_credentials"},
    auth=(AICORE_CLIENT_ID, AICORE_CLIENT_SECRET),
    timeout=30,
)
token_resp.raise_for_status()
print(token_resp)
access_token = token_resp.json()["access_token"]

# 2) Call embeddings on the deployed endpoint (OpenAI-compatible)
# Some tenants use /v2/inference/deployments/<id>/v1/embeddings
url = f"https://api.ai.prod.us-east-1.aws.ml.hana.ondemand.com/v2/inference/deployments/d2f38a301689e023/embeddings?api-version=2023-05-15"

headers = {
    "Authorization": f"Bearer {access_token}",
    "AI-Resource-Group": AICORE_RESOURCE_GROUP,
    "Content-Type": "application/json",
}

payload = {
    "model": "text-embedding-3-large",
    "input": "Hello from embeddings"
}

resp = requests.post(url, headers=headers, json=payload, timeout=60)
print("status:", resp.status_code)
print("body:", resp.text)          
print("request-id:", resp.headers.get("x-request-id") or resp.headers.get("x-correlation-id"))
resp.raise_for_status()

data = resp.json()
vector = data["data"][0]["embedding"]
print("Embedding length:", len(vector))
print("First 8 dims:", vector[:8])
