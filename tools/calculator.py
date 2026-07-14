from sympy import sympify


def calculator(expression: str):
    try:
        result = sympify(expression)
        return result
    except Exception as e:
        return {"error": str(e)}
