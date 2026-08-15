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
from my_tools.doc_exporter import export_document
from my_tools.excel_exporter import export_test_cases
from my_tools.generate_test_data import generate_test_data
from my_tools.selenium_test_generator import generate_selenium_test
from my_tools.playwright_test_generator import generate_playwright_test
from my_tools.api_test_generator import generate_api_test
from my_tools.failure_analyzer import analyze_failure
from my_tools.test_report_generator import generate_test_report
from my_tools.jira_create_issue import jira_create_issue
from my_tools.jira_qa_context import jira_qa_context
from my_tools.jira_qa_analyzer import jira_qa_analyzer

from my_tools.test_executor import (
    execute_selenium_tests,
    execute_playwright_tests
)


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
    "export_document": export_document,
    "export_test_cases": export_test_cases,
    "generate_test_data": generate_test_data,
    "generate_selenium_test": generate_selenium_test,
    "generate_playwright_test": generate_playwright_test,
    "generate_api_test": generate_api_test,
    "analyze_failure": analyze_failure,
    "generate_test_report": generate_test_report,
    "jira_create_issue": jira_create_issue,
    "jira_qa_context": jira_qa_context,
    "jira_qa_analyzer": jira_qa_analyzer,
    "execute_selenium_tests": execute_selenium_tests,
    "execute_playwright_tests": execute_playwright_tests,
    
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
        "parameters":{}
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
    },
    "export_document": {
        "description": "Export text content into a Word document",
        "parameters": {
            "content": "string"
        }
    },
    "export_test_cases": {
        "description": "Export generated test cases into an Excel file",
        "parameters": {
            "test_cases": "array"
        }
    },
    "generate_test_data": {
    "description": "Generate valid, invalid and edge-case test data",
    "parameters": {
        "requirement": "string"
    }
},

    "generate_selenium_test": {
    "description": "Generate Java Selenium TestNG automation code using Page Object Model",
    "parameters": {
        "test_case": "string",
        "test_data": "string"
    }
},
    "selenium_test_generator": {
    "description": "Generate Selenium automation test code",
    "parameters": {
        "test_case": "string",
        "test_data": "string"
    }
},

    "generate_playwright_test": {
        "description": "Generate Playwright automation test code using Page Object Model",
        "parameters": {
            "test_case": "string"
        }
    },

    "generate_api_test": {
        "description": "Generate Postman API test collection from API requirements",
        "parameters": {
            "requirement": "string"
        }
    },

    "analyze_failure": {
        "description": "Analyze QA automation failures and identify probable root causes",
        "parameters": {
            "failure_details": "string"
        }
    },

    "generate_test_report": {
        "description": "Generate a professional QA test execution report",
        "parameters": {
            "test_results": "string"
        }
    },
    "jira_create_issue": {
        "description": "Create a Jira issue in a project",
        "parameters": {
            "project_key": "string",
            "summary": "string",
            "description": "string",
            "issue_type": "string"
        }
    },
    "jira_qa_context": {
        "description": "Read a Jira issue and build complete QA context including description, comments, attachments and linked issues",
        "parameters": {
            "issue_key": "string"
        }
    },
    "jira_qa_analyzer": {
        "description": "Analyze Jira QA context as a senior QA engineer and identify scenarios, risks, coverage and missing requirements",
        "parameters": {
            "qa_context": "string"
        }
    },
    "execute_selenium_tests": {
    "description": "Execute Java Selenium TestNG automation tests and return structured execution results",
    "parameters": {}
},

    "execute_playwright_tests": {
    "description": "Execute Playwright automation tests and return structured execution results",
    "parameters": {}
},


}

Available_Tools_Names= list(Available_Tools.keys())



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
    
    

    return tool(**kwargs)

    
    
    
