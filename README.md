# Weather AI Agent

A simple AI-powered weather assistant that uses OpenAI's GPT-4 with Chain of Thought (CoT) reasoning to fetch and provide weather information for cities worldwide.

## Features

- Natural language weather queries
- Chain of Thought reasoning process visualization
- Fetches real-time weather data using wttr.in API
- Focused on weather-only queries (rejects non-weather questions)
- Step-by-step process tracking (START → PROCESS → TOOL → TOOL_OUTPUT → END)

## Prerequisites

- Python 3.7+
- OpenAI API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd weather-ai-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the agent:
```bash
python agent.py
```

Then enter your weather query:
```
> What is the temperature in Delhi?
```

The agent will show its reasoning process:
- 🔥 Thinking steps
- 🔨 Tool calls
- 🔧 Tool results
- 🤖 Final answer

## Example

```
> What is the weather in London?
🔥: The user wants to find the weather of London
🔥: Let me hand the process over to the tool fetch_weather
🔨 Calling tool: fetch_weather with input: London
🔧 Tool result: Weather in London is Partly cloudy +8°C
🤖: The weather in London is Partly cloudy +8°C
```

## How It Works

The agent uses a structured JSON format to communicate its reasoning process:
1. **START** - Initial understanding of the query
2. **PROCESS** - Reasoning steps
3. **TOOL** - Calling external tools (weather API)
4. **TOOL_OUTPUT** - Results from tools
5. **END** - Final response to user

## Limitations

- Only responds to weather-related queries
- Requires active internet connection
- Limited to cities available on wttr.in

