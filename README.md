## TheAgent
TheAgent is a Django-based AI application that combines LangGraph multi-agent orchestration, LLM-powered tools, and role-/user-aware authorization to support document management and movie discovery through a conversational interface.

The project uses a supervisor-style agent architecture to route user requests to specialized capabilities. Its document workflow works with application data through Django and LangChain tools, while its movie-discovery workflow uses the TMDB API. Permit.io is integrated to make authorization decisions for user-specific actions.

## Key Features
- Supervisor-based agent orchestration — coordinates specialized agents and routes requests to the appropriate capability using LangGraph and langgraph-supervisor.
- Document management — supports document-oriented operations through Django's application layer, Django ORM, and LangChain tools.
- Movie discovery — connects to the TMDB API to support movie-related queries.
- Tool-using LLM workflows — integrates LangChain with OpenAI chat models (GPT-4o) to interpret requests and invoke application tools.
- Authorization integration — uses Permit.io to evaluate whether a user is allowed to perform protected actions.
- Jupyter notebooks — includes notebooks for experimentation and development.
Technology Stack
Area	Technologies
Backend framework	Python, Django
Agent orchestration	LangGraph, langgraph-supervisor
LLM / tool integration	LangChain, langchain-openai, OpenAI GPT-4o
Authorization	Permit.io (permit)
Data access	Django ORM, SQLite (development/default project configuration)
External API	TMDB API
Configuration	python-decouple
Experimentation	Jupyter Notebook


## Architecture Overview

At a high level, a request flows through the application as follows:
1. Django application layer receives the request and provides the application context.
2. Supervisor agent interprets the request and selects the appropriate specialized agent.
3. Specialized agent uses its registered LangChain tools to carry out the requested operation.
   - Document-related requests use the document tools and Django-backed data.
   - Movie-related requests use the TMDB integration.
4. Authorization checks are performed through Permit.io for actions that require user-specific permissions.
5. The agent response is returned through the application.
The graph uses LangGraph orchestration and in-memory checkpointing in the inspected implementation. This should not be interpreted as durable, cross-process conversation persistence.
Repository Structure
TheAgent/
├── notebook/          # Jupyter notebooks for experimentation
├── src/               # Django application and agent implementation
├── requirements.txt   # Python dependencies
└── .gitignore
The src/ directory contains the application and agent code. Explore it for the Django project configuration, agent definitions, tool implementations, and external-service integrations.
Prerequisites
- Python 3.10 or later
- pip
- An OpenAI API key
- TMDB API credentials for movie-discovery functionality
- A Permit.io project and credentials for authorization functionality
Use the Python version supported by your installed Django and LangChain dependencies if your environment differs.
Getting Started
1. Clone the repository
git clone https://github.com/Prasanna-cpu/TheAgent.git
cd TheAgent
2. Create and activate a virtual environment
Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
The dependency list includes Django, LangChain, LangGraph, the LangGraph supervisor package, the OpenAI integration, Permit.io, python-decouple, Jupyter, and requests.
4. Configure environment variables
The application relies on credentials for external services. Configure the variables expected by the Django settings and integration code before starting the application.

At minimum, provide:
- OpenAI API key — for the OpenAI chat model integration.
- TMDB API key/token — for movie discovery.
- Permit.io credentials and configuration — for authorization checks.
The exact environment-variable names are defined in the project configuration and integration code; use those names when creating your local .env file. Do not commit API keys, tokens, or other secrets to version control.
5. Run database migrations
From the Django project directory (the directory containing manage.py):
python manage.py migrate
6. Start the development server
From the same directory:
python manage.py runserver
Open the local URL printed by Django in your terminal.
Note: The repository keeps its application code under src/. If manage.py is inside that directory, run the migration and server commands from src/ (or pass the appropriate path to manage.py).

## Running the Notebooks

The repository includes a notebook/ directory for interactive experimentation.
jupyter notebook
Select a notebook from the notebook/ directory in the Jupyter interface. Configure any required API credentials in your local environment before executing cells that call external services.
Dependencies
The primary dependencies are declared in [requirements.txt](requirements.txt):
- Django
- langchain
- langchain-openai
- langgraph
- langgraph-supervisor
- permit
- python-decouple
- requests
- jupyter
Security and Configuration Notes
- Keep OpenAI, TMDB, and Permit.io credentials outside source control.
- Apply authorization checks to protected operations; do not rely on the agent's natural-language reasoning as an access-control mechanism.
- Review Permit.io policies and resource/action definitions for your own deployment.
- The inspected graph configuration uses in-memory checkpointing. Configure a persistent checkpoint backend before relying on conversation state across process restarts or multiple application instances.
- SQLite is suitable for local development; choose and configure an appropriate database for a production deployment.
Current Scope and Limitations
- The project demonstrates agent orchestration and tool integration within a Django application.
- The inspected implementation uses in-memory LangGraph checkpointing; durable conversation storage is not claimed.
- Production deployment, horizontal scaling, and distributed execution are not assumed by this README.
- External API features require valid credentials and network access.
Contributing
Contributions and suggestions are welcome.
1. Fork the repository.
2. Create a feature branch.
3. Make focused changes and test them locally.
4. Open a pull request with a clear description of the change.
License
No license file was visible in the repository root during this review. Unless a license is added to the repository, reuse and redistribution permissions are not explicitly granted.
