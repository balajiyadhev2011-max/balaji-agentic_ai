class IntentRouter:

    def route(self, user_input):

        text = user_input.lower()

        if "bug report" in text or "bug" in text:
            return "bug_report_generation"

        elif "resume" in text:
            return "resume_generation"

        elif "interview" in text:
            return "interview_question_generation"

        else:
            return "general_task"