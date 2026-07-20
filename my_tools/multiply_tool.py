from google.genai import types


def multiply(a: int, b:int):
    return a*b

multiply_function=types.FunctionDeclaration(
    name="multiply",
    description=" multiply two numbers",
    parameters={
        "type":"OBJECT",
        "properties":{
            "a":{
                "type":"NUMBER",
                "description":"First Number"
            },
            "b":{
                "type":"NUMBER",
                "description":"Second Number"
            }
        },
        "required":["a","b"]
    }
)