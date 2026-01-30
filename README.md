# 🤖 Local ai-agent (Gemini cli)

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-lightgrey)
![Type](https://img.shields.io/badge/Type-AI%20Agent-purple)
![uv](https://img.shields.io/badge/uv-package%20manager-purple)
![Gemini](https://img.shields.io/badge/Google%20Gemini-API-orange?logo=google&logoColor=white)
![Feature](https://img.shields.io/badge/Feature-Tool%20Calling-yellow)
![Sandboxed](https://img.shields.io/badge/Sandboxed-Local%20Filesystem-success)
![Status](https://img.shields.io/badge/Status-Complete-success)

This project is a command-line ai-agent powered by Google Gemini.

The agent can reason over your prompt and dynamically call local tools to inspect files, read content, write new files, and run Python scripts — all inside a restricted working directory for safety.

It is designed for learning and playing, a minimal tool.

## What it does

When you run the agent with a prompt, it can:

1. Respond like a normal chatbot
2. Inspect the file system (list files and directories)
3. Read file contents (with size limits)
4. Create or overwrite files
5. Execute Python files and return their output
6. Chain multiple tool calls in a single conversation

All tool access is sandboxed to a predefined working directory.

## How it works (high level)

- Uses Google Gemini’s function calling
- The model decides when to call a tool
- Each tool is implemented as a Python function
- Tool responses are fed back into the conversation
- The loop continues until the model produces a final answer

## Requirements

- Python 3.x
- A Google Gemini API key
- python-dotenv
- google-generativeai (google.genai)

## Setup

Clone the repository

```shell
git clone https://github.com/nicoPuegher/ai-agent.git
cd your-repo-name
```

Create a virtual environment (optional but recommended)

```shell
python -m venv .venv
source .venv/bin/activate
```

Install dependencies

```shell
pip install -r requirements.txt
```

Create a .env file and add the following

```env
GEMINI_API_KEY=your_api_key_here
```

##Usage

Run the agent by passing a prompt as a command-line argument:

```shell
python main.py "Your prompt here"
```

Example:

```shell
python main.py "List all files in the project and explain what they do"
```

Enable verbose mode to see token usage and tool calls:

```shell
python main.py "Read main.py and summarize it" --verbose
```

## Available tools

The agent currently has access to the following tools:

`get_files_info.py`
Lists files in a directory, including file size and whether it’s a directory.

`get_file_content.py`
Reads a file’s contents with a maximum character limit.

`write_file.py`
Creates or overwrites a file with provided content.

`run_python_file.py`
Executes a Python file and returns stdout and stderr.

All tools are restricted to the configured working directory.

## Project structure

```graphql
.
├── main.py                 # Entry point and agent loop
├── prompts.py              # System prompt for the agent
├── config.py               # Global configuration (working dir, limits)
├── functions/
│ ├── call_function.py      # Tool dispatcher
│ ├── get_files_info.py     # Directory listing tool
│ ├── get_file_content.py   # File reading tool
│ ├── write_file.py         # File writing tool
│ └── run_python_file.py    # Python execution tool
└── .env                    # Environment variables (not committed)
```

## Safety notes

- File access is restricted using absolute path validation
- The agent cannot read or write outside the working directory
- Python execution is limited and time-boxed
- File reads are truncated to avoid large outputs

## Notes

- This project is intentionally minimal and synchronous
- Designed for learning, experimentation, and extension
- Not intended for production use without additional hardening
