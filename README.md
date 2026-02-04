# AI Operations Assistant

AI Operations Assistant is a local, agent-based AI system that accepts natural-language tasks, plans steps, calls tools/APIs, and returns structured results. The project demonstrates multi-agent reasoning, LLM usage, and integration with third-party APIs.  

---

## **Features**

- Multi-agent architecture:
  - **Planner Agent** – Converts user input into a step-by-step plan with selected tools.  
  - **Executor Agent** – Executes steps and calls APIs.  
  - **Verifier Agent** – Validates results and fixes missing or incorrect output.  
- LLM-powered reasoning using a **local free LLM** (Hugging Face GPT-2 / other models).  
- Integration with at least **two APIs** (GitHub, Weather).  
- Fully runnable **locally on your machine**.  

---

## **Project Structure**

ai_ops_assistant/
│
├── agents/
│ ├── planner.py # PlannerAgent logic
│ ├── executor.py # ExecutorAgent logic
│ └── verifier.py # VerifierAgent logic
│
├── tools/
│ ├── github_tool.py # GitHub API integration
│ └── weather_tool.py # Weather API integration
│
├── llm/
│ └── llm_client.py # Local LLM interface
│
├── main.py # Entry point
├── requirements.txt # Python dependencies
├── .env.example # Environment variables template
└── README.md


---

## **Setup Instructions**

1. **Clone the repository:**

```bash
git clone <your_github_repo_link>
cd ai_ops_assistant

2. Create a virtual environment:
python -m venv venv

3.Activate the virtual environment:

Windows (PowerShell):
.\venv\Scripts\activate

macOS/Linux:
source venv/bin/activate

4.Install dependencies:
pip install -r requirements.txt

5. Setup environment variables:
Copy .env.example to .env and update your API keys:
GITHUB_TOKEN=your_github_token
WEATHER_API_KEY=your_weather_api_key


Run the project:
python main.py

Terminal will prompt:
=== AI Operations Assistant ===
Enter your task:


Environment Variables (.env.example)

# GitHub API token for repo search
GITHUB_TOKEN=your_github_token_here

# Weather API key for current weather
WEATHER_API_KEY=your_weather_api_key_here

Integrated APIs

GitHub API – Search repositories and fetch stars, description, and URLs.

Weather API – Fetch current weather for a given city.

Example Prompts

Get the current weather in London and list top 3 GitHub repos about Python

Show the temperature in New York and find trending JavaScript repositories on GitHub

Provide weather in Tokyo and top 5 AI-related GitHub projects

Fetch weather in Mumbai and list popular React repositories on GitHub

What is the weather in Paris and top 3 Python machine learning repos on GitHub

Known Limitations / Tradeoffs

Local LLM (GPT-2) may not always produce perfectly structured JSON.

Free API usage may have rate limits.

Parallel execution of steps is not implemented (sequential execution only).

Offline testing uses fallback dummy tools if APIs or LLM output fail.


Evaluation Compliance

Multi-agent design (Planner, Executor, Verifier)

LLM used for structured plan generation

 Integrates GitHub and Weather APIs

 Produces end-to-end results

 No hard-coded responses in main workflow

 Running Locally
 python main.py


Notes

Make sure to activate your virtual environment before running.

Ensure API keys are valid for GitHub and Weather services.

For fully offline testing, dummy tools are provided in tools/.

Author: Kumar Prakhar
Date: 2026-02-04
