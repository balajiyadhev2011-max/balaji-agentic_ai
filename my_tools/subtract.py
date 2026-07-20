from google.genai import types


def subtract(a: int,b:int):
    return a-b

subtract_function= types.FunctionDeclaration(
    name="subtract",
    description="Subtract two numbers",
    parameters={
        "type": "OBJECT",
        "properties":{
            "a":{
                "type":"NUMBER",
                "description":"First Number",
            },
            "b":{
                "type":"NUMBER",
                "description":"Second Number"
            }
        },
        "required":["a","b"]
    }
)