"""itas170 — a small MCP server: this term's tools, offered to an agent.

An MCP server is a program that says "here are my tools" and then waits to
be asked. It does not think. The assistant (Claude Code, OpenCode, Claude
Desktop) is the client: it reads each tool's name, arguments and docstring,
decides when to call one, and shows you the result.

Run it by hand:   uv run --with fastmcp --with tiktoken server.py
Test it, no AI:   uv run --with fastmcp --with tiktoken client.py
Wire it in:       .mcp.json (Claude Code)   opencode.json (OpenCode)
"""
import subprocess

from fastmcp import FastMCP

mcp = FastMCP("itas170")


@mcp.tool
def count_tokens(text: str) -> int:
    """Count the tokens in `text` the way week 3 did (o200k_base)."""
    import tiktoken  # imported here so the server starts even without it

    return len(tiktoken.get_encoding("o200k_base").encode(text))


@mcp.tool
def ollama_models() -> str:
    """List the models this machine's Ollama has pulled (`ollama list`)."""
    r = subprocess.run(["ollama", "list"], capture_output=True, text=True,
                       timeout=20)
    return r.stdout or r.stderr


# ---- Your own tool (optional) goes below this line --------------------------
# Copy the pattern: the decorator, a function name the model will see, typed
# arguments, a one-line docstring (the model reads it to decide when to call
# you), and a return value. Keep it read-only: a tool that only looks can be
# trusted before a tool that changes things.


if __name__ == "__main__":
    # stdio: the client starts this process and talks to it over pipes
    mcp.run(show_banner=False)
