LLM MCP Demo
This project is a minimal viable product (MVP) demonstrating how to integrate an LLM agent with a custom tool using the Model Context Protocol (MCP). The core of this demo is a LangChain agent that communicates with a separate Python subprocess, which acts as an MCP server.

Core Features
LangChain Agent: Uses a Zero-Shot ReAct agent to reason about user queries and decide when to call the get_weather tool.

MCP Server: A simple Python script that acts as a weather tool server, communicating via standard input/output (stdin/stdout).

Tool Calling via Subprocess: Demonstrates a robust method for a LangChain tool to execute a separate process and handle data exchange.

Weather Simulation: The MCP server provides a mocked weather service for a specific location (Chandler, AZ).

Project Structure
llm-mcp-demo/
├── src/
│   └── llm_mcp_demo/
│       ├── __init__.py
│       ├── main.py                # LangChain Agent application
│       └── mcp_weather_server.py  # The MCP tool server
├── poetry.lock
├── pyproject.toml
└── README.md                    # This file


Prerequisites
Before running the project, please ensure you have the following software installed:

Python 3.11

Poetry: A dependency management tool for Python. If not already installed, please refer to the official Poetry website for instructions.

Ollama: Used to run the LLM locally. Please download and install from the official Ollama website.

After installing Ollama, run the following command to download the qwen3:1.7b model:

ollama pull qwen3:1.7b


Installation
From the project root directory, use Poetry to install all dependencies:

poetry install


How to Run
Ensure you have Ollama installed and running, and the qwen3:1.7b model downloaded.

From the project root directory, execute the following command to run the LangChain Agent:

poetry run python src/llm_mcp_demo/main.py


The agent will start, print its thought process, and ultimately call the mcp_weather_server.py to answer your weather query.