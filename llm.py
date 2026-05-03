import subprocess

ACTIONS = {
    "restart": ["docker", "restart", "self-healing-llm-app-1"],
    "scale": ["docker-compose", "up", "--scale", "app=2", "-d"]
}

def apply_fix(decision):
    action = decision.get("action")

    if action in ACTIONS:
        print(f"Applying action: {action}")
        subprocess.run(ACTIONS[action])
    else:
        print("No valid action. Manual intervention required.")