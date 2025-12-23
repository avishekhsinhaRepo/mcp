from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    '''
        Fetches the weather for a given location.
        Args:
            location (str): The location to get the weather for.
        Returns:
            str: A string describing the weather.   
    '''

    return f"The weather in {location} is sunny with a high of 75°F."

if __name__ == "__main__":
    mcp.run()
