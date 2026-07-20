from google.genai import types


def add(a:int ,b:int):
    return a+b

add_function= types.FunctionDeclaration(
    name= "add",
    description="add two numbers",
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
        "required": ["a","b"]
    }
)