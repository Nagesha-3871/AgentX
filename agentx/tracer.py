import uuid
import time
import functools
from agentx.core import init_db, save_trace

init_db()

def trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        run_id = str(uuid.uuid4())[:8]
        step_name = func.__name__
        start_time = time.time()
        status = "success"
        error_message = None
        result = None
        
        try:
            result = func(*args, **kwargs)
        except Exception as e:
            status = "error"
            error_message = str(e)
            raise e
        finally:
            end_time = time.time()
            save_trace(run_id, step_name, {"args": args, "kwargs": kwargs}, result, start_time, end_time, status, error_message)
            
        return result
    return wrapper