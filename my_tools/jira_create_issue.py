from integrations.jira.jira_service import JiraService


def jira_create_issue(
    project_key,
    summary,
    description,
    issue_type="Story",
):
    jira = JiraService()

    return jira.create_issue(
        project_key=project_key,
        summary=summary,
        description=description,
        issue_type=issue_type,
    )