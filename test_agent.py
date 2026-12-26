from agentx import trace
import time
import uuid

# Generate a single ID for the whole workflow
WORKFLOW_ID = str(uuid.uuid4())[:8]

@trace
def step_one():
    print(f"[{WORKFLOW_ID}] Fetching data...")
    time.sleep(1)
    return {"user": "Nagesha", "id": 101}

@trace
def step_two(data):
    print(f"[{WORKFLOW_ID}] Processing data...")
    time.sleep(0.5)
    return f"Processed: {data['user']}"

if __name__ == "__main__":
    print("--- Starting Workflow ---")
    res = step_one()
    step_two(res)
    print("--- Done ---")