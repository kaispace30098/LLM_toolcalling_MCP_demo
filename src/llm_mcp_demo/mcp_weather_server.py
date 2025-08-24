import sys
import json

def get_weather(location: str):
    """
    Simulates getting weather for a given location.
    """
    
    if "chandler, az" in location.lower(): 
        return {"temperature": "105F", "condition": "Sunny"}
    else:
        return {"temperature": "Unknown", "condition": "Data not available"}

if __name__ == "__main__":
    while True:
        try:
            # Read input from stdin
            line = sys.stdin.readline()
            if not line:
                break
            
            # Parse the JSON request
            request = json.loads(line)
            tool_name = request.get("tool_name")
            tool_input = request.get("tool_input")
            
            # Process the request
            if tool_name == "get_weather":
                result = get_weather(tool_input.get("location"))
                response = {
                    "tool_name": "get_weather",
                    "tool_output": result
                }
            else:
                response = {
                    "error": "Tool not found"
                }

            # Write the JSON response to stdout
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()

        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.stderr.flush()
            break