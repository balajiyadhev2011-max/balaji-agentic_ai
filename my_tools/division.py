from google.genai import types


def division(a: int, b: int):

    if b == 0:
        return "Cannot divided by zeero"
    return a / b


division_function = types.FunctionDeclaration(
    name="division",
    description="Divide two numbers",
    parameters={
        "type": "OBJECT",
        "properties": {
            "a": {
                "type": "NUMBER",
                "description": "First Number",
            },
            "b": {
                "type": "NUMBER",
                "description": "Second Number",
            },
        },
        "required": ["a", "b"],
    },
)
