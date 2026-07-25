import json


class parser:
    def parse(self, response):

        try:
            data = json.loads(response)

            return {"action": data["action"], "parameters": data["parameters"]}
        except Exception:
            return {"action": "None", "parameters": {}}
