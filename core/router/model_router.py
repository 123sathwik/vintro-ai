from models.openai_model.openai_client import generate_openai_response
from models.mistral_model.mistral_client import generate_mistral_response
from models.llama_model.llama_client import generate_llama_response

def route_query(query: str):
    """
    Routes the query to the most appropriate LLM based on intent keywords.
    """
    # V2.0 Core Routing Logic
    if "code" in query:
        print("[ModelRouter] Routing to OpenAI (Coding Specialist)")
        return generate_openai_response(query)
    elif "research" in query or "latest" in query:
        print("[ModelRouter] Routing to GPT-4 (Research Specialist)")
        return generate_openai_response(query) # Using OpenAI client for GPT-4 simulation
    elif "math" in query:
        print("[ModelRouter] Routing to Mistral (Math Specialist)")
        return generate_mistral_response(query)
    else:
        print("[ModelRouter] Routing to Llama (General)")
        return generate_llama_response(query)

if __name__ == "__main__":
    # Quick test
    print(route_query("Write a python script to sort a list."))
    print(route_query("What is the integral of x^2?"))
    print(route_query("Tell me a story about a space explorer."))
