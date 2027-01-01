"""Day 4. An agent: the model chooses a tool, this program runs it, and the result goes back to the model.

Run: python agent.py "Book a room at 10:00 for Karin"
"""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from llm import MODEL, client


async def run(task: str, max_steps: int = 6):
    """Return the final answer and the list of tool calls."""
    server = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("mcp_server.py"))])
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        tools = [{"type": "function", "function": {"name": t.name, "description": t.description, "parameters": t.inputSchema}}
                 for t in (await session.list_tools()).tools]
        messages, calls = [{"role": "user", "content": task}], []
        for _ in range(max_steps):  # an agent without a limit can go on for ever
            message = client.chat.completions.create(model=MODEL, messages=messages, tools=tools, temperature=0).choices[0].message
            if not message.tool_calls:
                return message.content, calls
            messages.append(message.model_dump(exclude_none=True))
            for call in message.tool_calls:
                arguments = json.loads(call.function.arguments)
                # >>> Run the tool with `await session.call_tool(name, arguments)`. Put its text in `text`:
                # >>> join the .text of every item in result.content with a newline.
                result = await session.call_tool(call.function.name, arguments)
                text = "\n".join(item.text for item in result.content)
                # <<<
                calls.append((call.function.name, arguments, text))
                # >>> Append a message with role "tool", the tool_call_id and the text, so that the model sees the result.
                messages.append({"role": "tool", "tool_call_id": call.id, "content": text})
                # <<<
        return "Stopped: too many steps", calls


if __name__ == "__main__":
    final, used = asyncio.run(run(" ".join(sys.argv[1:]) or "Book any free meeting room at 10:00 for Karin."))
    for name, arguments, text in used:
        print(f"[tool] {name}({arguments}) -> {text}")
    print(final)
