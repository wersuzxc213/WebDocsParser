import requests
import json

API_KEY = 'sk-ant-f8sN82QD4jbmVoamFpJxSNprLwgeH9fIUsohbEDr'
MODEL = 'claude-haiku-4.5'
API_URL = 'https://orproject.online/v1/messages'

HEADERS = {
    'x-api-key': API_KEY,
    'content-type': 'application/json',
    'anthropic-version': '2023-06-01'
}

resp = requests.post(
    API_URL,
    headers=HEADERS,
    json={
        'model': MODEL,
        'max_tokens': 1024,
        'messages': [
            {'role': 'user', 'content': 'Hello! Please confirm your model name and version.'}
        ]
    },
    timeout=60
)

print(f"Status Code: {resp.status_code}")
print("Response:")
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))
