from integrations.jira.jira_service import JiraService
import json


def jira_create_issue(
    project_key,
    summary,
    description,
    issue_type="Story",
):
    jira = JiraService()

    if isinstance(description, (dict, list)):
        description = json.dumps(
            description,
            indent=2,
            ensure_ascii=False
        )

    return jira.create_issue(
        project_key=project_key,
        summary=summary,
        description=description,
        issue_type=issue_type,
    )