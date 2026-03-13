def calculate(expression):
    """
    Evaluates a mathematical expression.
    """
    try:
        # Note: eval is used here as per user request, but should be used cautiously in production.
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Calculation error: {e}"
