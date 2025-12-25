# agentcore/error_utils.py
import re

def format_error_path(error_message: str) -> str:
    """
    Format error message into a readable path structure.
    
    Input format:
        "[GraphA: nodeX] [GraphB: nodeY] [Tool.method] [LLMClient.invoke] Error reason"
    
    Output format:
        Error Path:
          → GraphA: nodeX
          → GraphB: nodeY
          → Tool.method
          → LLMClient.invoke
        Final Error: Error reason
    """
    path_parts = re.findall(r'\[([^\]]+)\]', error_message)
    final_error = re.sub(r'\[([^\]]+)\]\s*', '', error_message).strip()
    
    if not path_parts:
        return error_message
    
    formatted = "Error Path:\n"
    for part in path_parts:
        formatted += f"  → {part}\n"
    
    if final_error:
        formatted += f"Final Error: {final_error}"
    
    return formatted


def auto_wrap_error(method):
    """
    Decorator that automatically wraps exceptions with method context.
    
    Usage:
        @auto_wrap_error
        def some_method(self, ...):
            # your logic here
    """
    def wrapped(self, *args, **kwargs):
        try:
            result = method(self, *args, **kwargs)
            return result
        except Exception as e:
            class_name = self.__class__.__name__
            method_name = method.__name__
            raise Exception(f"[{class_name}.{method_name}] {e}")
    return wrapped


def test_wrapper(test_func):
    """
    Wrapper for test functions to handle errors gracefully.
    Catches errors, formats them, and continues execution.
    
    Usage:
        @test_wrapper
        def test_something():
            # test logic here
    """
    def wrapped(*args, **kwargs):
        try:
            result = test_func(*args, **kwargs)
            print("✓ Test passed!")
            return result
        except Exception as e:
            formatted_error = format_error_path(str(e))
            print("✗ Test failed!")
            print(formatted_error)
            # Don't raise - let other tests continue
    return wrapped