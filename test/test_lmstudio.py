# test_lmstudio.py
import requests
import json

url = "http://localhost:1234/v1/chat/completions"

data = {
    "model": "qwen2.5-coder",
    "messages": [
        {"role": "user", "content": "write a hello world in python"}
    ],
    "temperature": 0.7,
    "max_tokens": 500
}

try:
    response = requests.post(url, json=data)
    print("✅ Status:", response.status_code)
    print("\n📝 Response:")
    print(response.json()["choices"][0]["message"]["content"])
except Exception as e:
    print("❌ Error:", e)