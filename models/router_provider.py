from models.llm_router import LLMRouter


_router = None


def get_router():

    global _router

    if _router is None:
        print("Creating LLMRouter singleton...")
        _router = LLMRouter()

    return _router