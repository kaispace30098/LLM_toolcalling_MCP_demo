import asyncio
import os
import subprocess
import json
from typing import Optional, Type, Dict, Any

from langchain.agents import initialize_agent, AgentType
from langchain.tools import BaseTool
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate

class MCPWeatherTool(BaseTool):
    name: str = "get_weather"
    description: str = "Useful for when you need to find the weather for a location. Input is a string representing the location, e.g., 'Chandler, AZ'."

    def _run(self, location: str) -> str:
        # Get the absolute path of the current script's directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        # Construct the absolute path to the MCP server script in the same directory
        mcp_server_path = os.path.join(script_dir, 'mcp_weather_server.py')
        
        # Define the command to run the MCP server using the absolute path
        command = ["python", mcp_server_path]
        
        # Create the JSON request
        request = {
            "tool_name": self.name,
            "tool_input": {"location": location}
        }
        
        # Convert to JSON string
        json_request = json.dumps(request) + "\n"
        
        try:
            # Run the subprocess and communicate via stdin/stdout
            process = subprocess.Popen(
                command,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True  # Use text mode for strings
            )
            
            # Send the request and read the response
            stdout_data, stderr_data = process.communicate(input=json_request)
            
            if process.returncode != 0:
                return f"Error executing MCP server: {stderr_data}"

            # Parse the JSON response
            response = json.loads(stdout_data)
            tool_output = response.get("tool_output")
            
            if tool_output and "temperature" in tool_output:
                return f"The weather in {location} is {tool_output['temperature']} and {tool_output['condition']}."
            else:
                return "Failed to get a valid response from the weather tool."

        except Exception as e:
            return f"An error occurred: {e}"

def main():
    # Initialize Ollama LLM
    llm = Ollama(model="qwen3:1.7b")

    # Define the tools the agent can use
    tools = [
        MCPWeatherTool()
    ]

    # Initialize the agent
    agent = initialize_agent(
        tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True
    )

    # Run the agent with a user query
    user_query = "What's the weather in Chandler, AZ?"
    print(f"User query: {user_query}")
    agent.run(user_query)

if __name__ == "__main__":
    main()