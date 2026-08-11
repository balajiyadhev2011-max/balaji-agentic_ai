from integrations.jira.jira_service import JiraService


def jira_qa_context(issue_key):

    jira = JiraService()

    context = jira.get_issue_context(issue_key)

    description = context.get("description")

    description_text = ""

    if isinstance(description, dict):

        for block in description.get("content", []):

            for content in block.get("content", []):

                if content.get("type") == "text":
                    description_text += content.get("text", "")

    elif isinstance(description, str):

        description_text = description

    qa_context = f"""
JIRA ISSUE: {context.get("issue_key")}

ISSUE TYPE:
{context.get("issue_type")}

STATUS:
{context.get("status")}

PRIORITY:
{context.get("priority")}

SUMMARY:
{context.get("summary")}

DESCRIPTION:
{description_text}

COMMENTS:
"""

    comments = context.get("comments", [])

    if comments:

        for comment in comments:

            qa_context += f"""
Author: {comment.get("author")}
Created: {comment.get("created")}

{comment.get("body")}

"""

    else:

        qa_context += "None\n"

    qa_context += "\nATTACHMENTS:\n"

    attachments = context.get("attachments", [])

    if attachments:

        for attachment in attachments:

            qa_context += f"""
Filename: {attachment.get("filename")}
Type: {attachment.get("mime_type")}
Size: {attachment.get("size")}
URL: {attachment.get("url")}

"""

    else:

        qa_context += "None\n"

    qa_context += "\nLINKED ISSUES:\n"

    linked_issues = context.get("linked_issues", [])

    if linked_issues:

        for issue in linked_issues:

            qa_context += f"""
Key: {issue.get("key")}
Summary: {issue.get("summary")}

"""

    else:

        qa_context += "None\n"

    return qa_context.strip()