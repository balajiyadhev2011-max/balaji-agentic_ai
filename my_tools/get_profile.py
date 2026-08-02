from rag.rag_tool import rag_search

def get_profile():
    query = f"Give me the Bala profile"

    profile = rag_search(query)

    if not profile:

     return "profile not found"

    return profile 