"""client.py — talk to server.py with no assistant in the loop.

This is the same conversation Claude Code has with the server, typed out:
"what tools do you have?", then "call this one with these arguments".
Reading the answers here first means that when the assistant later says
"I used count_tokens", you know exactly what happened.

Run:  uv run --with fastmcp --with tiktoken client.py
"""
import asyncio
from pathlib import Path

from fastmcp import Client


async def main():
    async with Client(Path("server.py")) as c:  # a .py file: start it, stdio
        print("tools:")
        for t in await c.list_tools():
            print(f"  {t.name:15} {t.description.splitlines()[0]}")
        r = await c.call_tool("count_tokens",
                              {"text": "Strawberry has three r's."})
        print("\ncount_tokens ->", r.data)
        r = await c.call_tool("ollama_models", {})
        print("\nollama_models ->")
        print(r.data)


asyncio.run(main())
