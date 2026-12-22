
import random
from fastmcp import FastMCP

# Create a FastMCP server instance
mcp = FastMCP(name="Simple Calculator Server")


@mcp.tool()
def roll_dice(n_dice: int = 1) -> list[int]:
    """
    Roll n 6-sided dice and return the results.
    Example: roll_dice(3) -> [2, 5, 1]
    """
    if n_dice < 1:
        raise ValueError("Number of dice must be at least 1.")

    if n_dice > 100:
        raise ValueError("Maximum 100 dice allowed.")

    return [random.randint(1, 6) for _ in range(n_dice)]


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """
    Add two numbers together.
    Example: add_numbers(10, 20) -> 30
    """
    return a + b


@mcp.tool()
def subtract_numbers(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide_numbers(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")

    return a / b


if __name__ == "__main__":
    # Start remote MCP server using HTTP transport
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )
