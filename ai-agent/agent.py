# ai-agent/agent.py
import os
from dotenv import load_dotenv
from agents import Agent, Runner
from agents.mcp import MCPServerStdio

load_dotenv()

# ✅ FIX: 'uv run' ki jagah seedha 'python' use kiya.
# Ab ye Docker ki installed libraries access kar lega.
server_params = {
    "command": "python",
    "args": ["/app/mcp-server/main.py"],
    "env": os.environ.copy()
}

mcp_server = MCPServerStdio(server_params, client_session_timeout_seconds=30)

def create_todo_agent():
    return Agent(
        name="TodoAgent",
        instructions="""
        You are a helpful productivity assistant.
        You can help users manage their tasks (create, list, update, delete) using the provided tools.
        When calling tools, always use the session_token provided by the user.
        """,
        mcp_servers=[mcp_server],
        model="gpt-4o-mini"
    )

async def chat_with_agent(message: str, agent: Agent):
    async with mcp_server:
        result = await Runner.run(agent, message)
        return result.final_output



# import os
# from dotenv import load_dotenv
# from mcp.client.stdio import stdio_client
# from mcp import ClientSession, StdioServerParameters
# from openai import OpenAI

# load_dotenv()

# # MCP Server Settings (Apne PC ka sahi path check kar lein)
# server_params = StdioServerParameters(
#     command="python",
#     args=["D:/Mahneera/Coding/checking_practice/Hackathon_to_do_app/hackathon-todo/mcp-server/main.py"],
#     env=os.environ.copy()
# )

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# async def chat_with_agent(message: str, agent=None):
#     async with stdio_client(server_params) as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
            
#             # OpenAI se Intelligent reply lena
#             response = client.chat.completions.create(
#                 model="gpt-4o-mini",
#                 messages=[
#                     {"role": "system", "content": "You are a Todo Assistant. Use the provided MCP tools to manage tasks."},
#                     {"role": "user", "content": message}
#                 ]
#             )
#             return response.choices[0].message.content

# def create_todo_agent():
#     return "TodoAgent" # Placeholder taake main.py crash na ho