from agents.agent import Agent


_agent = None


def get_agent():

    global _agent

    if _agent is None:
        print("Creating Agent instance...")
        _agent = Agent()

    return _agent