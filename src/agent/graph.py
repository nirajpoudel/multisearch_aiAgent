import os
from dotenv import load_dotenv
from typing import Annotated, List
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from agent.web_operations import serp_search
from agent.prompts import get_bing_analysis_messages, get_google_analysis_messages, get_duck_analysis_messages, get_brave_analysis_messages, get_synthesis_messages

load_dotenv()

#apis
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE")
DEEPSEEK_API_BASE = os.getenv("DEEPSEEK_API_BASE")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL")
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "agent"

#llm
llm = ChatOpenAI(model_name = DEEPSEEK_MODEL,
                 openai_api_base = DEEPSEEK_API_BASE,
                 openai_api_key = DEEPSEEK_API_KEY,
                 temperature=0
                 )

#state to pass through graph. 
class State(TypedDict):
    messages: Annotated[List, add_messages]
    user_question :  str | None
    google_result: str | None
    bing_result: str | None
    duckduckgo_result: str | None
    brave_result: str | None
    google_analysis: str | None
    bing_analysis: str | None
    duckduckgo_analysis: str | None
    brave_analysis: str | None
    final_answer: str | None

def google_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching google for: {user_question}")
    google_result = serp_search(user_question, engine="google")
    #print(google_result)
    return {"google_result": google_result}

def bing_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching bing for: {user_question}")
    bing_result = serp_search(user_question, engine="bing")
    #print(bing_result)
    return {"bing_result": bing_result}

def duckduckgo_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching duckduckgo for: {user_question}")
    duckduckgo_result = serp_search(user_question, engine="duckduckgo")
    #print(duckduckgo_result)
    return {"duckduckgo_result": duckduckgo_result}

def brave_search(state: State):
    user_question = state.get("user_question", "")
    print(f"Searching brave for: {user_question}")
    brave_result = serp_search(user_question, engine="brave")
    #print(brave_result)
    return {"brave_result": brave_result}

def analyze_google_result(state: State):
    print("Analyzing google results!")
    user_question = state.get("user_question", "")
    google_results = state.get("google_result", "")
    messages = get_google_analysis_messages(user_question, google_results)
    reply = llm.invoke(messages)
    return {"google_analysis": reply.content}

    
def analyze_bing_result(state: State):
    print("Analyzing bing results!")
    user_question = state.get("user_question", "")
    bing_results = state.get("bing_result", "")
    messages = get_bing_analysis_messages(user_question, bing_results)
    reply = llm.invoke(messages)
    return {"bing_analysis": reply.content}

def analyze_duckduckgo_result(state: State):
    print("Analyzing duckduckgo results!")
    user_question = state.get("user_question", "")
    duckduckgo_results = state.get("duckduckgo_result", "")
    messages = get_duck_analysis_messages(user_question, duckduckgo_results)
    reply = llm.invoke(messages)
    return {"duckduckgo_analysis": reply.content}

def analyze_brave_result(state: State):
    print("Analyzing brave results!")
    user_question = state.get("user_question", "")
    brave_results = state.get("brave_result", "")
    messages = get_brave_analysis_messages(user_question, brave_results)
    reply = llm.invoke(messages)
    return {"brave_analysis": reply.content}


def synthesize_analysis(state: State):
    print("combining all results together!!")
    user_question = state.get("user_question", "")
    google_analysis = state.get("google_analysis", "")
    bing_analysis = state.get("bing_analysis", "")
    duck_analysis = state.get("duckduckgo_analysis")
    brave_analysis = state.get("brave_analysis")
    messages= get_synthesis_messages(user_question, google_analysis, bing_analysis, duck_analysis, brave_analysis)
    reply = llm.invoke(messages)
    final_answer = reply.content
    return {
        "final_answer": final_answer,
        "messages": [{
            "role": "assistant",
            "content": final_answer
        }]
    }

def build_graph():
#nodes
    graph_builder = StateGraph(State)
    graph_builder.add_node("google_search", google_search)
    graph_builder.add_node("bing_search", bing_search)
    graph_builder.add_node("duckduckgo_search", duckduckgo_search)
    graph_builder.add_node("brave_search", brave_search)
    graph_builder.add_node("analyze_google_result", analyze_google_result)
    graph_builder.add_node("analyze_bing_result", analyze_bing_result)
    graph_builder.add_node("analyze_duckduckgo_result", analyze_duckduckgo_result)
    graph_builder.add_node("analyze_brave_result", analyze_brave_result)
    graph_builder.add_node("synthesize_analysis", synthesize_analysis)

    #connect
    graph_builder.add_edge(START, "google_search")
    graph_builder.add_edge(START, "bing_search")
    graph_builder.add_edge(START, "duckduckgo_search")
    graph_builder.add_edge(START, "brave_search")
    graph_builder.add_edge("google_search", "analyze_google_result")
    graph_builder.add_edge("bing_search", "analyze_bing_result")
    graph_builder.add_edge("duckduckgo_search", "analyze_duckduckgo_result")
    graph_builder.add_edge("brave_search", "analyze_brave_result")
    graph_builder.add_edge("analyze_google_result", "synthesize_analysis")
    graph_builder.add_edge("analyze_bing_result", "synthesize_analysis")
    graph_builder.add_edge("analyze_duckduckgo_result", "synthesize_analysis")
    graph_builder.add_edge("analyze_brave_result", "synthesize_analysis")
    graph_builder.add_edge("synthesize_analysis", END)

    graph = graph_builder.compile()
    return graph

#execute graph
def run_chatbot():
    print("Multiple source research agent")
    print("Type 'exit' to quit\n")
    while True:
        user_input = input("Ask me anything: ")
        if user_input.lower() == "exit":
            print("Bye!")
            break
        state = {
            "messages": [{
                "role": "user",
                "content": user_input
            }],
            "user_question": user_input,
            "google_result": None,
            "bing_result": None,
            "duckduckgo_result": None,
            "brave_result": None,
            "google_analysis": None,
            "bing_analysis": None,
            "duckduckgo_analysis": None, 
            "brave_analysis": None,
            "final_answer" : None,
        }
        print("\n Starting parallel research ....")
        print("Launching Google, Bing, Duckduckgo, Brave searches....\n")
        graph = build_graph()
        final_state = graph.invoke(state)
        if final_state.get("final_answer"):
            print(f"\nFinal Answer: \n{final_state.get("final_answer")}\n")
        
        print("-"* 60)

# if __name__ == "__main__":
#     run_chatbot()