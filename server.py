from mcp.server.fastmcp import FastMCP
from tools.weather import get_weather as fetch_weather
from tools.date import get_current_date

mcp = FastMCP("Travel MCP Server")


@mcp.tool()
def get_weather(city: str) -> str:
    """Returns the current weather for a city."""
    return fetch_weather(city)


@mcp.tool()
def get_current_date_tool() -> str:
    """Returns today's date in a human-readable format."""
    return get_current_date()


if __name__ == "__main__":
    mcp.run()
