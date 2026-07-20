import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from google import genai
from google.genai import types
from dotenv import load_dotenv
from my_tools.multiply_tool import multiply, multiply_function
from my_tools.add import add, add_function
from my_tools.subtract import subtract, subtract_function
from my_tools.division import division, division_function
from my_tools.tool_router import execute_tool
import os


#load.env file
load_dotenv()

#Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")

)

#tell gemini about multiply function

#tell gemini about add function


#tell gemini about subtraction

# create Tool
tool= types.Tool(
    function_declarations=[
        multiply_function,
        add_function,
        subtract_function,
        division_function]
    

)
#user question
while True:
    user_question = input ("you:")
    if user_question.lower()== "exit":
        break

#allow gemini to use the tool
    config = types.GenerateContentConfig(
    tools=[tool]
)
    response = client.models.generate_content(
    model= "gemini-flash-latest",
    contents= user_question,
    config=config

)
    

    part= response.candidates[0].content.parts[0]
    
    if not part.function_call:
       print("AI:", response.text)
       continue
    function_name= part.function_call.name

    a=part.function_call.args["a"]
    b=part.function_call.args["b"]
    
    result= execute_tool(
        function_name,
        a,
        b
    )

    # print("Tool Result:", result)

    function_response = types.Part.from_function_response(
    name=function_name,
    response={
        "result": result
    }
)

    final_response = client.models.generate_content(
    model="gemini-flash-latest",
    contents=[
        user_question,
        part,
        function_response
    ]
)

    print("AI:", final_response.text)
    
