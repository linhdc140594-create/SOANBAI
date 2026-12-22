# -*- coding: utf-8 -*-
import os
import sys
import json
import requests
from dotenv import load_dotenv

load_dotenv(r"d:/GitHub/SOANBAI-main/.env")
api_key = os.getenv("APIVN_API_KEY")
base_url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/")
model = "claude-sonnet-5-5"

def call_api(prompt, system_prompt="You are an expert Math teacher and LaTeX exam author."):
    url = f"{base_url}/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    res = requests.post(url, json=payload, headers=headers, timeout=180)
    res.raise_for_status()
    return res.json()["choices"][0]["message"]["content"]

print(f"Loaded API caller with key {api_key[:10]}...")
