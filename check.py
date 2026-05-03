import requests
import random
import time
from llm_engine.analyze import analyze_system
from automation.fix import apply_fix

APP_URLS = [
    "http://app:8000/",
    "http://app:8000/memory",
    "http://app:8000/db"
]

def get_fake_metrics():
    return {
        "cpu": random.randint(10, 100),
        "memory": random.randint(10, 100)
    }

def monitor():
    url = random.choice(APP_URLS)

    try:
        requests.get(url, timeout=2)
        print("System healthy")
    except Exception as e:
        log = str(e)
        metrics = get_fake_metrics()

        print("🚨 Issue detected")
        print("Log:", log)
        print("Metrics:", metrics)

        decision = analyze_system(log, metrics)

        print("🧠 LLM Decision:", decision)

        apply_fix(decision)

if __name__ == "__main__":
    while True:
        monitor()
        time.sleep(5)