from integrations.jira.jira_client import JiraClient


class JiraService:

    def __init__(self):
        self.client = JiraClient()

    def get_myself(self):
        return self.client.get("/rest/api/3/myself")

    def get_issue(self, issue_key):
        return self.client.get(
            f"/rest/api/3/issue/{issue_key}?expand=renderedFields"
        )

    def get_issue_context(self, issue_key):

        issue = self.get_issue(issue_key)

        fields = issue.get("fields", {})

        context = {
            "issue_key": issue.get("key"),
            "summary": fields.get("summary"),
            "description": fields.get("description"),
            "status": (
                fields.get("status", {}).get("name")
                if fields.get("status")
                else None
            ),
            "priority": (
                fields.get("priority", {}).get("name")
                if fields.get("priority")
                else None
            ),
            "issue_type": (
                fields.get("issuetype", {}).get("name")
                if fields.get("issuetype")
                else None
            ),
            "labels": fields.get("labels", []),
            "comments": [],
            "attachments": [],
            "linked_issues": [],
        }

        # Comments
        comment_data = fields.get("comment", {})

        for comment in comment_data.get("comments", []):
            context["comments"].append({
                "author": (
                    comment.get("author", {}).get("displayName")
                    if comment.get("author")
                    else None
                ),
                "body": comment.get("body"),
                "created": comment.get("created"),
                "updated": comment.get("updated"),
            })

        # Attachments
        for attachment in fields.get("attachment", []):
            context["attachments"].append({
                "filename": attachment.get("filename"),
                "mime_type": attachment.get("mimeType"),
                "size": attachment.get("size"),
                "url": attachment.get("content"),
            })

        # Linked issues
        for link in fields.get("issuelinks", []):

            if link.get("outwardIssue"):
                linked = link["outwardIssue"]

            elif link.get("inwardIssue"):
                linked = link["inwardIssue"]

            else:
                continue

            context["linked_issues"].append({
                "key": linked.get("key"),
                "summary": (
                    linked.get("fields", {}).get("summary")
                    if linked.get("fields")
                    else None
                ),
            })

        return context

    def get_issue_types(self, project_key):
        response = self.client.get(
            f"/rest/api/3/issue/createmeta/{project_key}/issuetypes"
        )

        return response.get("issueTypes", [])

    def create_issue(
        self,
        project_key,
        summary,
        description,
        issue_type="Story",
    ):

        issue_type_ids = {
            "Epic": "10006",
            "Subtask": "10007",
            "Story": "10008",
            "Bug": "10041",
            "Task": "10042",
    }

        if issue_type not in issue_type_ids:
            raise ValueError(
                f"Unsupported issue type: {issue_type}"
            )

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
                    "id": issue_type_ids[issue_type]
                }
            }
        }

        return self.client.post(
            "/rest/api/3/issue",
            payload
    )

    def update_issue(
        self,
        issue_key,
        summary=None,
        description=None
    ):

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
            raise ValueError(
                "At least one field is required"
            )

        payload = {
            "fields": fields
        }

        return self.client.put(
            f"/rest/api/3/issue/{issue_key}",
            payload
        )