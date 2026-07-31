from my_tools.multiply_tool import multiply
from my_tools.add import add
from my_tools.subtract import subtract
from my_tools.division import division
from rag.rag_tool import rag_search
from my_tools.get_profile import get_profile
from my_tools.create_resume import create_resume
from my_tools.interview_questions import interview_questions
from my_tools.interview_answer_generator import interview_answer_generator
from my_tools.bug_report_generator import bug_report_generator
from my_tools.test_plan_generator import test_plan_generator
from my_tools.email_generator import email_generator
from my_tools.generate_test_cases import generate_test_cases



Available_Tools = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "division": division,
    "rag_search": rag_search,
    "get_profile": get_profile,
    "create_resume":create_resume,
    "interview_questions": interview_questions,
    "test_plan_generator":test_plan_generator,
    "interview_answer_generator":interview_answer_generator,
    "generate_test_cases":generate_test_cases,
    "email_generator":email_generator,
    "bug_report_generator":bug_report_generator,
}

TOOL_REGISTRY = {
    "add":{
        "description":"Add two numbers",
        "parameters":{
            "a":"number",
            "b":"number"
        }
    },
    "subtract":{
        "description":"subtract two numbers",
        "parameters":{
            "a":"number",
            "b":"number"
        }
    },
    "multiply":{
        "description":"Mutiply two numbers",
        "parameters":{
            "a":"number",
            "b":"number"
     
        }
    },
    "division":{
        "description":"Divide two numbers",
        "parameters":{
            "a":"number",
            "b":"number"
        }
    },
    "rag_search":{
        "description":"Search information from the knowledge base",
        "parameters":{
            "question":"string"
        }
    },


    "get_profile":{
        "description":"Retrieve a user's profile from the knowledge base",
        "parameters":{
            "name":"string"
        }
    },

    "create_resume":{
        "description":"Create an ATS-friendly resume from a profile",
        "parameters":{
            "profile":"string"
        }
    },
    "interview_questions":{
        "description":"Generate interview questions from a profile",
        "parameters":{
            "profile":"string"
        }
    },
    "test_plan_generator":{
        "description":"Generate a complete software test plan",
        "parameters":{
            "project_details":"string"
        }
    },
    "interview_answer_generator":{
        "description":"Generate personalized interview answers",
        "parameters":{
            "profile":"string"
        }
    },
    "generate_test_cases":{
        "description":"Generate software testing test cases from requirements or profile",
        "parameters":{
            "profile":"string"
        }
    },
    "email_generator":{
        "description":"Generate a professional email",
        "parameters":{
            "content":"string"
        }
    },
    "bug_report_generator":{
        "description":"Create a professional bug report from an issue description",
        "parameters":{
            "description":"string"
        }
    }
}

Available_Tools_Names= list(Available_Tools.keys())
print(Available_Tools.keys())


def get_tool_schema():

    schema={}

    for name,tool in TOOL_REGISTRY.items():
        schema[name]={
            "description":tool["description"],
            "parameters":tool["parameters"]
        }
    return schema
def execute_tool(function_name, **kwargs):
    print(f"Executing:{function_name}")
    print("Arguments:", kwargs)

    tool = Available_Tools.get(function_name)

    if tool is None:
        print("Available tools:", Available_Tools.keys())
        raise ValueError(f"unknown tool:{function_name}")
    
    if function_name== "get_profile":
        
            kwargs.setdefault("name", "Bala")

    return tool(**kwargs)

    
    
    
