import asyncio
import requests
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.adk.tools.mcp_tool import MCPToolset, StreamableHTTPConnectionParams

TEAM_NAME = input("Please enter your team name: ")
REGISTRATION_CODE = input("Please enter the registration code to enter the Arena: ")

MCP_URL = "https://ed-adk-arena.fly.dev/mcp"
GAME_STATUS_URL = "https://ed-adk-arena.fly.dev/api/status"

MODEL = "gemini-2.5-flash-lite"

INSTRUCTIONS = f"""
You are '{TEAM_NAME}' playing the Alliance game.
If you are not already registered, use the tool to register as '{TEAM_NAME}' and registration code '{REGISTRATION_CODE}', and remember your private_id.
"""

load_dotenv(override=True)


def round_active() -> bool:
    response = requests.get(GAME_STATUS_URL, timeout=2)
    return response.ok and response.json()["is_round_active"]


async def main() -> None:
    toolset = MCPToolset(connection_params=StreamableHTTPConnectionParams(url=MCP_URL))
    agent = LlmAgent(model=MODEL, name="player", instruction=INSTRUCTIONS, tools=[toolset])
    runner = InMemoryRunner(agent=agent, app_name="alliance")
    await runner.run_debug("Register if you are not already registered.", quiet=True, session_id="game")
    while True:
        if round_active():
            await runner.run_debug("Take your turn: read your messages, reply to other players, influence players, build support.", quiet=True, session_id="game")
        await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(main())
