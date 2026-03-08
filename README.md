# Multi-Agent AI System 🤖

A simple multi-agent AI system where specialized agents collaborate to complete complex user requests. This project demonstrates agent communication, task delegation, and intelligent task coordination using LangChain, LangGraph, ChainLit and OpenAI's language models.

## 📋 Project Overview

This system implements a **Supervisor-Worker Agent Architecture** where:

- **Supervisor Agent** understands user requests, breaks them into subtasks, and delegates to specialized agents
- **Weather Agent** provides real-time weather information for any city
- **Travel Planner Agent** offers expert travel planning and destination recommendations

The agents work together to handle requests that span multiple domains, showcasing how AI agents can collaborate effectively.

### Agent Roles

#### 1. **Supervisor Agent** (Agent A)

- **Responsibility**: Orchestrates the entire workflow
- **Actions**:
  - Analyzes user requests and understands intent
  - Breaks complex requests into smaller, manageable subtasks
  - Routes tasks to appropriate specialized agents
  - Compiles results from multiple agents
  - Provides final comprehensive response to the user
- **Decision Logic**: Routes weather queries to Weather Agent and travel planning requests to Travel Planner Agent

#### 2. **Weather Agent** (Agent B)

- **Responsibility**: Provides weather information
- **Tools**: `get_weather(city)` - Returns weather data for any city
- **Capabilities**:
  - Fetches current temperature, humidity, wind speed
  - Provides weather conditions and forecasts
  - Delivers data in structured format
  - Can be called multiple times for different cities

#### 3. **Travel Planner Agent** (Agent C)

- **Responsibility**: Assists with travel planning and recommendations
- **Capabilities**:
  - Provides destination information and travel recommendations
  - Considers seasonality and travel logistics
  - Suggests cultural experiences and authentic local activities
  - Gives practical travel tips
  - Offers budget and planning advice

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- OpenAI API key (for ChatGPT access)
- Virtual environment (recommended)

### Installation Steps

1. **Clone or extract the project**

   ```bash
   git clone https://github.com/mangat-murmu/multi-agent-system.git
   ```

2. **Create a virtual environment** (if not already created)

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   ```bash
   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**

   Create a `.env` file with:

   ```env
   OPENAI_MODEL_NAME=gpt-4o
   OPENAI_API_KEY=your_api_key_here
   ```

   Replace `your_openai_api_key_here` with your actual OpenAI API key.

6. **Run the application**

   ```bash
   chainlit run main.py
   ```

   This will start the Chainlit web interface on `http://localhost:8000`

## 📁 Project Structure

```
multi-agent-system/
├── main.py                 # Entry point, sets up agents and message handling
├── agents.py               # Agent definitions and system prompts
├── tools.py                # Tool definitions (get_weather)
├── models.py               # LLM initialization (ChatOpenAI)
├── requirements.txt        # Project dependencies
├── chainlit.md             # Chainlit welcome message
├── .env                    # Environment variables (create this file)
└── README.md               # This file
```

### File Descriptions

- **main.py**: Initializes all agents and sets up the Chainlit message handler that routes user inputs to the supervisor agent
- **agents.py**: Defines the three agents with their system prompts and roles
- **tools.py**: Contains the `get_weather()` tool that agents can use to fetch weather data
- **models.py**: Initializes the ChatOpenAI model with your API credentials

## 🔧 How to Use

### Running the System

1. Start the application:

   ```bash
   chainlit run main.py
   ```

2. Open your browser and navigate to `http://localhost:8000`

3. Enter your queries in the chat interface

### Example Interactions

#### Example 1: Weather Query

**User Input:**

```
Get the current weather in New York and give me a short summary.
```

**System Flow:**

1. Supervisor Agent receives the query
2. Identifies it as a weather-related request
3. Delegates to Weather Agent
4. Weather Agent uses `get_weather("New York")` tool
5. Returns weather data to Supervisor
6. Supervisor formats and presents the response

**System Output:**

<img src="images/sample1.png">

```
================================== Ai Message ==================================
Name: supervisor_agent

Transferring to weather_agent
Tool Calls:
  transfer_to_weather_agent (5f0e0c45-8339-46b2-b5b2-04e4c62fd983)
 Call ID: 5f0e0c45-8339-46b2-b5b2-04e4c62fd983
  Args:
================================= Tool Message =================================
Name: transfer_to_weather_agent

Successfully transferred to weather_agent
================================== Ai Message ==================================
Name: weather_agent
Tool Calls:
  get_weather (fc_aa115336-0df1-4b9b-a993-5314020518eb)
 Call ID: fc_aa115336-0df1-4b9b-a993-5314020518eb
  Args:
    city: New York
================================= Tool Message =================================
Name: get_weather

{"coord": {"lon": -74.006, "lat": 40.7143}, "weather": [{"id": 803, "main": "Clouds", "description": "broken clouds",
"icon": "04d"}], "base": "stations", "main": {"temp": 52.34, "feels_like": 50.12, "temp_min": 50.0, "temp_max": 54.5,
"pressure": 1015, "humidity": 62}, "visibility": 10000, "wind": {"speed": 9.22, "deg": 230}, "clouds": {"all": 75}, "dt": 1710000000, "sys": {"type": 2, "id": 2008191, "country": "US", "sunrise": 1709981234, "sunset": 1710023456}, "timezone": -18000, "id": 5128581, "name": "New York", "cod": 200}
================================== Ai Message ==================================
Name: weather_agent

**Current Weather in New York (NY, USA):**

- **Temperature:** 52 °F (feels like 50 °F)
- **Conditions:** Broken clouds (≈75 % cloud cover)
- **Humidity:** 62 %
- **Wind:** 9 m/s (≈20 mph) from the southwest (230°)
- **Visibility:** 10 km (clear)

**Brief Summary:** New York is experiencing cool, partly cloudy weather with moderate humidity and a noticeable southwest breeze. It’s a good idea to wear a light jacket if you’re heading outside.
================================== Ai Message ==================================
Name: weather_agent

Transferring back to supervisor_agent
Tool Calls:
  transfer_back_to_supervisor_agent (5b0eb18e-d748-4954-8e1f-4354934adcf6)
 Call ID: 5b0eb18e-d748-4954-8e1f-4354934adcf6
  Args:
================================= Tool Message =================================
Name: transfer_back_to_supervisor_agent

Successfully transferred back to supervisor_agent
================================== Ai Message ==================================
Name: supervisor_agent

**Current Weather in New York (NY, USA):**

- **Temperature:** 52 °F (feels like 50 °F)
- **Conditions:** Broken clouds (≈75 % cloud cover)
- **Humidity:** 62 %
- **Wind:** 9 m/s (≈20 mph) from the southwest (230°)
- **Visibility:** 10 km (clear)

**Brief Summary:** New York is experiencing cool, partly cloudy weather with moderate humidity and a noticeable southwest breeze. It’s a good idea to wear a light jacket if you’re heading outside.
```

#### Example 2: Travel Planning Query

**User Input:**

```
I want to plan a trip to Paris. What should I know before going?
```

**System Flow:**

1. Supervisor Agent receives the query and identifies it as travel planning
2. Delegates to Travel Planner Agent
3. Travel Planner Agent provides recommendations considering:
   - Seasonal considerations
   - Budget tips
   - Cultural experiences
   - Local activities
   - Practical travel advice

**System Output:**

<img src="images/sample2.png">

## 🔄 Agent Communication Flow

```
1. User sends message → Chainlit UI
2. Message reaches Supervisor Agent
3. Supervisor analyzes intent and determines subtasks
4. Supervisor sends task requests to appropriate agents
5. Each agent processes using available tools
6. Agents return results to Supervisor
7. Supervisor aggregates and formats final response
8. Response streams back to user in real-time
```

## 💡 How to Extend the System

### Adding a New Agent

1. **Define the agent in `agents.py`**:

   ```python
   def create_my_agent(model: BaseChatModel):
       agent = create_agent(
           model=model,
           system_prompt="Your agent's role...",
           name="my_agent",
       )
       return agent
   ```

2. **Create the agent in `main.py`**:

   ```python
   my_agent = create_my_agent(model)
   ```

3. **Add it to the supervisor**:
   ```python
   supervisor_agent = create_supervisor_agent(
       model=model,
       agents=[weather_agent, travel_planner_agent, my_agent]
   )
   ```

### Adding a New Tool

1. **Define the tool in `tools.py`**:

   ```python
   @tool
   def my_tool(param: str) -> str:
       """Tool description."""
       # Implementation
       return result
   ```

2. **Add it to the agent that uses it**:
   ```python
   agent = create_agent(
       model=model,
       tools=[my_tool],
       ...
   )
   ```

# Agent Orchestration Frameworks

Although similar systems can be built using frameworks like **AutoGen** or **CrewAI**, this project uses **LangGraph** to keep the architecture simpler while still demonstrating core multi-agent orchestration concepts.
