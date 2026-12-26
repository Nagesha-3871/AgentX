from agentx import trace
import time
import json

# --- Scenario 1: Basic Success & Failure ---
@trace
def simple_success():
    return {"status": "ok"}

@trace
def simple_failure():
    raise ValueError("Basic assertion failed")

# --- Scenario 2: API & Network Simulations ---
@trace
def api_timeout():
    time.sleep(3) # Simulate slow network
    raise TimeoutError("API Gateway timed out after 3000ms")

@trace
def rate_limit_exceeded():
    raise ConnectionError("HTTP 429: Too Many Requests - Token Limit Reached")

@trace
def invalid_api_key():
    raise PermissionError("HTTP 401: Invalid API Key provided")

# --- Scenario 3: AI/LLM Specific Errors ---
@trace
def context_window_overflow():
    # Simulating a massive prompt that exceeds model limits
    large_data = "A" * 100000 
    raise MemoryError(f"Context window exceeded: {len(large_data)} tokens > 8192 limit")

@trace
def hallucination_check():
    # Simulating an agent returning unexpected format
    return {"response": "I cannot answer that due to safety guidelines."}

@trace
def json_parse_error_agent():
    # Agent returns broken JSON string instead of object
    return "{ 'broken': json }"

# --- Scenario 4: Data Complexity & Serialization ---
@trace
def complex_nested_data():
    return {
        "user": {"id": 1, "prefs": ["dark_mode", "notifications"]},
        "metadata": {"timestamp": time.time()}
    }

@trace
def empty_input_handler():
    return None

@trace
def binary_data_simulation():
    # Simulating handling of an image or file bytes
    return b'\x89PNG\r\n\x1a\n' 

# --- Scenario 5: Logic & State Errors ---
@trace
def division_by_zero():
    return 10 / 0

@trace
def key_error_simulation():
    data = {"name": "AgentX"}
    return data["missing_key"]

@trace
def type_mismatch():
    return "Result: " + 123

# --- Scenario 6: Multi-Step Workflow Simulation ---
@trace
def workflow_step_1():
    return {"step": 1, "data": "raw"}

@trace
def workflow_step_2(data):
    if not data: raise ValueError("Workflow interrupted: No data from step 1")
    return {"step": 2, "processed": True}

@trace
def workflow_step_3(data):
    return {"final": "Complete"}

# --- Execution Loop ---
if __name__ == "__main__":
    print("🚀 Starting AgentX Stress Test (25 Scenarios)...")
    
    tests = [
        simple_success, simple_failure, api_timeout, rate_limit_exceeded,
        invalid_api_key, context_window_overflow, hallucination_check,
        json_parse_error_agent, complex_nested_data, empty_input_handler,
        binary_data_simulation, division_by_zero, key_error_simulation,
        type_mismatch, workflow_step_1, workflow_step_2, workflow_step_3
    ]
    
    # Run some tests multiple times to reach 25+ traces
    for i in range(2):
        for test in tests:
            try:
                if test.__name__ == 'workflow_step_2':
                    test({"step": 1, "data": "raw"})
                elif test.__name__ == 'workflow_step_3':
                    test({"step": 2, "processed": True})
                else:
                    test()
            except Exception:
                pass # We expect failures
            
    print("✅ Stress Test Complete! Check your dashboard.")