# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI
# from langchain.tools import tool
# from langchain.agents import create_agent
# from langgraph.prebuilt import react_agent
# from dotenv import load_dotenv

# load_dotenv()

# def main():
#     llm = ChatOpenAI(model_name = "gpt-4", temperature=0) #model = ChatOpenAI(temperature = 0)
#     tools = []
    
#     agent_executer = create_agent(llm, tools)
#     print("Hi! How can I assist you today?") 
#     print("You can ask me any math problem or any other question you have in mind.")
    
#     while True:
#         user_input = input("\nUser: ").strip()
#         if user_input.lower() in ["exit", "quit"]:
#             break
#         print("\nAgent: ", end="")
#         for chunk in agent_executer.stream(
#             {"messages": [HumanMessage(content=user_input)]}
#         ):
#             if "agent" in chunk and "messages" in chunk["agent"]:
#                 for message in chunk["agent"]["messages"]:
#                     if message["type"] == "message":
#                         print(message.content, end="")
#                        # print(message["content"], end="", flush=True)
        
#         print()
        
# if __name__ == "__main__":
#     main()