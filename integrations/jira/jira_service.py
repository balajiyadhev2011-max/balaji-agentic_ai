from integrations.jira.jira_client import JiraClient


class JiraService:

    def __init__(self):
        self.client = JiraClient()

    def get_myself(self):
        return self.client.get("/rest/api/3/myself")

    def get_issue(self, issue_key):
        return self.client.get(f"/rest/api/3/issue/{issue_key}")

    def create_issue(
        self,
        project_key,
        summary,
        description,
        issue_type="Story",
    ):

        payload = {
            "fields": {
                "project": {
                    "key": project_key
                },
                "summary": summary,
                "description": {
                    "type": "doc",
                    "version": 1,
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [
                                {
                                    "type": "text",
                                    "text": description
                                }
                            ]
                        }
                    ]
                },
                "issuetype": {
                    "name": issue_type
                }
            }
        }

        return self.client.post(
            "/rest/api/3/issue",
            payload
        )

    def update_issue(self, issue_key, summary=None, description=None):

        fields = {}

        if summary:
            fields["summary"] = summary

        if description:
            fields["description"] = {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": description
                            }
                        ]
                    }
                ]
            }

        if not fields:
            raise ValueError("At least one field is required")

        payload = {
            "fields": fields
        }

        return self.client.put(
            f"/rest/api/3/issue/{issue_key}",
            payload
        )