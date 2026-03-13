from tools.calculator import calculate
from tools.python_executor import run_python
from tools.web_search import search_web
from observability.live_stream.event_bus import publish_event

def detect_and_run_tool(query):
    """
    Detects if a query requires a specific tool and executes it.
    """
    query_lower = query.lower().strip()
    
    if query_lower.startswith("calculate"):
        expression = query_lower.replace("calculate", "").strip()
        publish_event({"stage": "tool_execution", "tool": "calculator", "status": "running"})
        result = calculate(expression)
        publish_event({"stage": "tool_execution", "tool": "calculator", "status": "completed"})
        return result

    if query_lower.startswith("run python"):
        code = query_lower.replace("run python", "").strip()
        publish_event({"stage": "tool_execution", "tool": "python_executor", "status": "running"})
        result = run_python(code)
        publish_event({"stage": "tool_execution", "tool": "python_executor", "status": "completed"})
        return result

    if query_lower.startswith("search"):
        publish_event({"stage": "tool_execution", "tool": "web_search", "status": "running"})
        result = search_web(query)
        publish_event({"stage": "tool_execution", "tool": "web_search", "status": "completed"})
        return result

    return None
