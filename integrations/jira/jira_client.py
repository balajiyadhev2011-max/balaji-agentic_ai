import os
import requests
from dotenv import load_dotenv


load_dotenv()


class JiraClient:

    def __init__(self):

        self.base_url = os.getenv("JIRA_BASE_URL")
        self.email = os.getenv("JIRA_EMAIL")
        self.api_token = os.getenv("JIRA_API_TOKEN")

        if not self.base_url:
            raise ValueError("JIRA_BASE_URL is not configured")

        if not self.email:
            raise ValueError("JIRA_EMAIL is not configured")

        if not self.api_token:
            raise ValueError("JIRA_API_TOKEN is not configured")

        self.base_url = self.base_url.rstrip("/")

        self.auth = (self.email, self.api_token)

        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    def get(self, endpoint):

        url = f"{self.base_url}{endpoint}"

        response = requests.get(
            url,
            auth=self.auth,
            headers=self.headers,
        )

        response.raise_for_status()

        return response.json()

    def post(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"

        response = requests.post(
            url,
            auth=self.auth,
            headers=self.headers,
            json=payload,
        )
        print("JIRA STATUS:", response.status_code)
        print("JIRA RESPONSE:", response.text)

        response.raise_for_status()

        return response.json()

    def put(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"

        response = requests.put(
            url,
            auth=self.auth,
            headers=self.headers,
            json=payload,
        )

        response.raise_for_status()

        if response.text:
            return response.json()

        return None