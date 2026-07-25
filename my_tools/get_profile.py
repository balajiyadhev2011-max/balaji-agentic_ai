from rag.rag_tool import rag_search

def get_profile(name):
    query = f"Give me the profile of {name}"

    profile = rag_search(query)

    if not profile:

     return "profile not found"

    return profile 