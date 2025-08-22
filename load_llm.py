from crewai import  LLM

def load_llm():
    llm = LLM(
        model= "ollama/gpt-oss:20b",
        base_url= "http://localhost:11434"
    )
    return llm