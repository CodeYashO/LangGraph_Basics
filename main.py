from langgraph.graph import StateGraph , START , END
from typing import Optional, TypedDict
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

openai_client = OpenAI()

# Step - 1 defining State
class AgentState(TypedDict):
    user_query : str
    llm_response : str


# Step - 2 Defining Node
def agent_node(state : AgentState):
    print(f"\n\n\n {state}")
    response = openai_client.chat.completions.create(
        model = os.getenv("OPENAI_MODEL" , "gpt-4.1-nano"),
        messages = [ 
            { "role" : "user" , "content" : state["user_query"]}
        ]
    )
    return {
        "llm_response" : response.choices[0].message.content
    }

# Step - 3 Building Graph
graph_builder = StateGraph(AgentState) # this builds the graph according to state

# Step - 5 Registering/Adding all nodes to graph
graph_builder.add_node("agent_node" , agent_node)

# Step - 6 Connecting nodes with edges (adding edges)
graph_builder.add_edge(START , "agent_node")
graph_builder.add_edge("agent_node" , END)

# Step - 7 Compiling the graph 
graph = graph_builder.compile()

# Step - 8 Starting/Invoking the Agent/Graph
result = graph.invoke(
    {
        "user_query": "Explain Python in one sentence."
    }
)

print(result)
