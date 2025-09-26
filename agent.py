import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain import hub
from langchain.agents import AgentExecutor, create_react_agent

from rag_tool import build_retriever_tool
from custom_tools import check_order_status

def create_agent_executor():
    """
    Creates the agent by assembling the LLM, tools, and a ReAct prompt.
    """
    load_dotenv()
    if "GOOGLE_API_KEY" not in os.environ:
        print("Error: GOOGLE_API_KEY not found in .env file.")
        exit()

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    retriever_tool = build_retriever_tool()
    tools = [retriever_tool, check_order_status]

    prompt = hub.pull("hwchase17/react")

    agent = create_react_agent(llm, tools, prompt)

    # ADD THE FIX HERE
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True, 
        handle_parsing_errors=True # This is the safety net
    )
    
    return agent_executor

# This block is for testing and can be left as is
if __name__ == '__main__':
    agent_executor = create_agent_executor()
    
    print("\n--- Testing the RAG tool ---")
    query1 = "What is your return policy?"
    response1 = agent_executor.invoke({"input": query1})
    print(f"\nUser Query: {query1}")
    print(f"Final Agent Response: {response1['output']}")

    print("\n" + "="*50 + "\n")

    print("--- Testing the Custom Tool ---")
    query2 = "Can you check the status for order 456?"
    response2 = agent_executor.invoke({"input": query2})
    print(f"\nUser Query: {query2}")
    print(f"Final Agent Response: {response2['output']}")