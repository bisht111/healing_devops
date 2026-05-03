import requests
import json

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"

def analyze_system(log, metrics):
    prompt = f"""
You are a DevOps engineer.

Analyze the issue and return JSON only:
{{
  "issue": "...",
  "action": "restart | scale | none",
  "reason": "..."
}}

Logs:
{log}

Metrics:
CPU: {metrics['cpu']}%
Memory: {metrics['memory']}%
"""

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    output = response.json()["response"]

    try:
        return json.loads(output)
    except:
        return {"action": "restart", "issue": "unknown", "reason": "fallback"}