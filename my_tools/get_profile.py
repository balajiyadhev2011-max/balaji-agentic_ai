from rag.rag_tool import rag_search

def get_profile(name ="Bala"):

    from memory.memory import Memory

    memory = Memory()

    data = memory.load_memory()

    query = f"Give me the {name} profile"

    profile = rag_search(query)

    if profile:

     return profile  
    
    return data