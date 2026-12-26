from agentx import trace
import time

@trace
def fetch_user_data():
    time.sleep(1)
    return {"user": "Nagesha", "id": 101}

@trace
def process_payment(data):
    if data['id'] == 0:
        raise ValueError("Invalid User ID")
    time.sleep(0.5)
    return "Payment Processed"

if __name__ == "__main__":
    print("Starting Agent Workflow...")
    data = fetch_user_data()
    process_payment(data)
    print("Workflow Complete.")