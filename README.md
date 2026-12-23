# Travel Agent — Multi-Agent Trip Planner (Google ADK)

A modular multi-agent travel planning application built with the [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/) and Gemini models. It takes a trip request and runs specialized research agents in parallel before synthesizing an end-to-end itinerary with flights, hotels, daily food, per-attraction ticket prices, local transport, and a total budget breakdown in Indian Rupees (`₹` / INR).

The repository also includes a `practice/` progression covering core ADK building blocks—single agents, session memory, built-in and custom tools, and sandboxed code execution.

---

## Architecture & Workflow

![Multi-Agent Travel Planner Architecture Overview](image/architecture-overview.png)

The main orchestrator (`travel_planner`) uses a **Parallel + Sequential** multi-agent pipeline:

```mermaid
flowchart TD
    U["User Prompt (e.g. 7-day BLR <-> DXB trip)"] --> S["TripPlannerAgent (SequentialAgent)"]
    S --> P["TravelAgent (ParallelAgent)"]
    P --> F["FlightAgent (LlmAgent)<br/>Tools: duckduckgo_search, weather_tool<br/>output_key: flight_agent_response"]
    P --> SG["SightSeeingAgent (LlmAgent)<br/>Tool: duckduckgo_search<br/>output_key: sightseeing_response"]
    P --> H["HotelAgent (LlmAgent)<br/>Tool: duckduckgo_search<br/>output_key: hotel_response"]
    F --> IP["ItineraryPlannerAgent (LlmAgent)<br/>Reads session state keys"]
    SG --> IP
    H --> IP
    IP --> OUT["Complete Start-to-End Plan & INR Budget Summary"]
```

### How It Works Step by Step

1. **Parallel Research (`TravelAgent` — `ParallelAgent`):**
   - **`FlightAgent` (`flight_agent/agent.py`):** Defaults to Bangalore (`BLR`) as the origin when none is specified, searches online via `duckduckgo_search` for outbound and return flights, schedules, flight numbers, and INR prices, and fetches live weather via `weather_tool` when coordinates are provided. Saves its findings to `flight_agent_response`.
   - **`SightSeeingAgent` (`sightseeing_agent/agent.py`):** Searches for destination attractions, assigns individual entry/ticket prices in `₹` (`₹0 / Free` when free), and estimates airport transfers, Silver Nol Card, Metro/tram, and taxi costs in `₹`. Saves its findings to `sightseeing_response`.
   - **`HotelAgent` (`hotel_agent/agent.py`):** Researches Budget, Mid-Range, and Luxury hotel stays (per-night and total stay cost in `₹`) alongside daily breakfast/lunch/dinner and total trip food costs in `₹`. Saves its findings to `hotel_response`.

2. **Sequential Synthesis (`TripPlannerAgent` — `SequentialAgent`):**
   - **`ItineraryPlannerAgent` (`itinerary_planner_agent/agent.py`):** Reads `{flight_agent_response?}`, `{sightseeing_response?}`, and `{hotel_response?}` from ADK session state and builds one cohesive output:
     - Outbound & return flight details and ticket costs (`₹`)
     - Hotel recommendations across tiers (`₹`)
     - Complete start-to-end daily schedule (departure arrival, morning/afternoon/evening activities with per-spot ticket prices, local travel routes/costs, meals, and return journey)
     - Itemized **Overall Expected Cost Summary** (`₹`) across Budget, Mid-Range, and Luxury tiers

---

## Project Structure

```text
.
├── main.py                        # CLI entry point running travel_planner_agent via InMemoryRunner
├── Dockerfile                     # Container build for Render (Python 3.12 + adk web on $PORT)
├── .dockerignore                  # Excludes .venv, .env, .adk/, practice/, image/, caches from image
├── requirements.txt               # Python dependencies (google-adk, ddgs, requests, python-dotenv)
├── .env                           # Local environment variables (GOOGLE_API_KEY, git-ignored)
├── .env.example                   # Example environment template (copy to .env)
├── .gitignore                     # Ignores .venv, .env, caches, .adk/, logs, IDE files
├── image/                         # Architecture overview & ADK Web UI screenshots
│   ├── adk-web-ui-output.png
│   └── architecture-overview.png
├── tools/                         # Shared tool & config modules (no __init__.py so adk web ignores it)
│   ├── model_config.py            # Shared Gemini model factory with HttpRetryOptions (429/500/503/504)
│   ├── search_tool.py             # duckduckgo_search via DDGS (duckduckgo,startpage,yahoo backends)
│   └── weather_tool.py            # get_weather FunctionTool calling Open-Meteo API (graceful 429 fallback)
├── flight_agent/                  # Standalone & sub-agent package for flights + weather
│   ├── __init__.py
│   └── agent.py
├── sightseeing_agent/             # Standalone & sub-agent package for attractions + local travel
│   ├── __init__.py
│   └── agent.py
├── hotel_agent/                   # Standalone & sub-agent package for hotels + food budgets
│   ├── __init__.py
│   └── agent.py
├── itinerary_planner_agent/       # Standalone & sub-agent package for final INR itinerary synthesis
│   ├── __init__.py
│   └── agent.py
├── travel_planner/                # Main SequentialAgent + ParallelAgent orchestrator package
│   ├── __init__.py
│   └── agent.py
└── practice/                      # Progressive learning & practice examples
    ├── 01-simple-agent.py
    ├── 02-simple-agent-memory.py
    ├── 03-simple-agent-tool-duck-duck-go-search.py
    ├── 03-simple-agent-tool-google-search.py
    ├── 04-simple-agent-tool-code-execution.py
    └── 05-simple-agent-custom-tool.py
```

---

## Tech Stack

- **Framework:** Google Agent Development Kit (`google-adk`) — `LlmAgent`, `ParallelAgent`, `SequentialAgent`, `InMemoryRunner`, `FunctionTool`, `PreloadMemoryTool`, `BuiltInCodeExecutor`, `Gemini`, `adk web`
- **Models & Retries:** Gemini (`gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`) via Google AI Studio API, configured with `HttpRetryOptions` (6 attempts, exponential backoff for `429`, `500`, `503`, `504`) in `tools/model_config.py`
- **Web Search (Free-Tier Friendly):** `ddgs` (`DDGS`) using `duckduckgo,startpage,yahoo` backends with a 5-second timeout
- **Weather Data:** Open-Meteo Forecast API (`https://api.open-meteo.com/v1/forecast`) via `requests` with graceful fallback if rate-limited
- **Deployment & Runtime:** Python 3.12+, `python-dotenv`, Docker (`Dockerfile`) for Render Web Service hosting

---

## Setup

1. **Create and activate a virtual environment** (Windows PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**

   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure your API key:**

   Copy `.env.example` to `.env` in the project root and set your Gemini API key:

   ```powershell
   Copy-Item .env.example .env
   ```

   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

---

## Running the Project

### Option 1: CLI (`main.py`)

```powershell
python .\main.py
```

### Option 2: ADK Web UI (`adk web`)

From the project root with `.venv` activated:

```powershell
adk web
```

Open `http://127.0.0.1:8000` in your browser and select **`travel_planner`** (`TripPlannerAgent`) for the full end-to-end planner, or pick any individual agent (`flight_agent`, `sightseeing_agent`, `hotel_agent`, `itinerary_planner_agent`) to test it standalone.

To launch only the main orchestrator in `adk web`:

```powershell
adk web travel_planner
```

**Example prompt for `adk web`:**

```text
Plan a 7-day trip from Bangalore to Dubai and back to Bangalore from 24-Dec-2026 to 31-Dec-2026. Search online for real flights to pick with flight numbers, departure and arrival timings, and give a complete start-to-end itinerary with flight cost, hotel, food, each sightseeing cost, local travel cost, and overall expected cost in INR.
```

### Live Output Preview (`adk web`)

![ADK Web UI Live Output](image/adk-web-ui-output.png)

---

## Deploying to Render (Free Tier with ADK Web UI)

The repository includes a [`Dockerfile`](Dockerfile) and [`.dockerignore`](.dockerignore) configured to serve the ADK Web UI on Render's free tier (no credit card required):

1. Push your repository to GitHub (`main`).
2. In the [Render Dashboard](https://dashboard.render.com), select **New + → Web Service** and connect your repository.
3. Choose **Language / Runtime: Docker** and **Instance Type: Free**.
4. Under **Environment Variables**, add `GOOGLE_API_KEY` with your Gemini API key.
5. Deploy the service—Render builds `Dockerfile` (`adk web --host 0.0.0.0 --port ${PORT:-10000} --session_service_uri=memory:// --artifact_service_uri=memory:// .`) and exposes the live UI (for example, `https://trip-planner-agent-xamz.onrender.com/dev-ui/`). Select **`travel_planner`** in the top dropdown to run the full pipeline.

---

## Practice & Learning Scripts (`practice/`)

| Script | Concept Covered | Details |
| --- | --- | --- |
| `01-simple-agent.py` | Basic ADK Agent | Single `Agent` (`gemini-3.5-flash-lite`) executed via `InMemoryRunner.run_debug()`. |
| `02-simple-agent-memory.py` | Session & Memory | `LlmAgent` with `PreloadMemoryTool`, saving a session via `memory_service.add_session_to_memory()` and recalling it in a follow-up turn. |
| `03-simple-agent-tool-google-search.py` | Built-in Search Grounding | Demonstrates ADK's built-in `google_search` tool (requires Search Grounding quota / billing in Google AI Studio). |
| `03-simple-agent-tool-duck-duck-go-search.py` | Free-Tier Web Search Tool | Wraps `DDGS().text()` in a Python function tool so tool calling works on the Gemini API Free tier. |
| `04-simple-agent-tool-code-execution.py` | Code Execution | Uses `BuiltInCodeExecutor` so the agent writes and executes Python to compute flight duration. |
| `05-simple-agent-custom-tool.py` | Custom `FunctionTool` | Wraps `get_weather(coords)` calling the Open-Meteo API for live weather by latitude/longitude. |

Run any practice script from the root directory:

```powershell
python .\practice\01-simple-agent.py
python .\practice\02-simple-agent-memory.py
python .\practice\03-simple-agent-tool-duck-duck-go-search.py
python .\practice\04-simple-agent-tool-code-execution.py
python .\practice\05-simple-agent-custom-tool.py
```

---

## Troubleshooting & Notes

- **Google Search Grounding quota (`429 RESOURCE_EXHAUSTED`):** Built-in `google_search` uses a separate grounding quota that may be `0` on unbilled Free-tier AI Studio keys. The main `travel_planner` pipeline and `practice/03-simple-agent-tool-duck-duck-go-search.py` use `ddgs` instead so they run on the Free tier.
- **Deprecated models (`404 NOT_FOUND`):** `gemini-2.5-flash` and `gemini-2.5-flash-lite` return `404 NOT_FOUND` for newer API users; this repo uses `gemini-3.5-flash-lite` / `gemini-3.1-flash-lite`.
- **Transient `503 UNAVAILABLE`:** During peak Gemini API load, `ParallelAgent` calls can hit `503 UNAVAILABLE`. `tools/model_config.py` configures `HttpRetryOptions` (up to 6 attempts with exponential backoff) on all four main agents to recover automatically.
- **Open-Meteo `429 Too Many Requests` on shared hosting:** Shared cloud IPs (such as Render free tier) can occasionally be rate-limited by Open-Meteo. `tools/weather_tool.py` catches `requests.RequestException` and returns a structured error so `FlightAgent` falls back to typical seasonal weather without crashing the pipeline.
- **`adk web` on Windows:** ADK forces `--no-reload` on Windows to preserve subprocess support for tools, so restart `adk web` (`Ctrl+C`, then `adk web`) after editing agent files.
