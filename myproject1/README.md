🎓 Local AI Lesson Planner: Agentic AI Crew
Welcome to my Agentic AI project. This isn't just a template; it's a fully customized, 100% private multi-agent system designed to generate high-quality educational lesson plans using CrewAI and Ollama.

💡 The "Aha!" Moment & Engineering Journey
Yesterday, the project "ran," but it was a struggle. Today, I refactored the entire infrastructure to move from a "working prototype" to "production-ready code."

The Technical Challenge: Running complex agents locally often triggers middleware logging conflicts. I faced persistent atexit shutdown errors where the system would crash during cleanup.

My Engineering Solutions:

Process Lifecycle Management: Implemented os.\_exit(0) to take manual control of the shutdown sequence, bypassing faulty background logging threads.

Logger Hijacking: Forced litellm and crewai loggers to CRITICAL at runtime to ensure a clean, silent terminal output.

Defensive Programming: Used hasattr checks to safely unregister background hooks, ensuring the system is robust and environment-agnostic.

🛠️ Tech Stack & Requirements
Framework: crewAI

Local LLM Engine: Ollama (Running Llama 3.2)

Dependency Manager: UV

Python Version: >=3.10 <3.14

🚀 Installation
Install UV (if not already installed):

Bash
pip install uv
Install Dependencies:

Bash
crewai install
Ollama Setup: Ensure Ollama is running locally with your chosen model:

Bash
ollama run llama3.2
⚙️ Configuration & Customization
To protect privacy and ensure local execution, I've hardened the environment:

Environment: Telemetry is disabled via CREWAI_DISABLE_TELEMETRY=true.

Agents: Defined in src/myproject1/config/agents.yaml.

Tasks: Defined in src/myproject1/config/tasks.yaml.

Logic: Custom "Bulletproof" entry point in src/myproject1/main.py to handle process cleanup.

🏃‍♂️ Running the Project
To kickstart your crew of AI agents:

Bash
crewai run
Current Topic: Fractions (Class Level: 6)

📂 Project Structure Highlights
project.toml & uv.lock: Modern dependency tracking for reproducible builds.

src/myproject1/tools/: Custom tools for agent expansion.

src/myproject1/main.py: Features my custom "Silencer Block" to prevent terminal clutter.

👨‍💻 About the Developer
Built by a B.Tech CSE (AI & ML) graduate focused on building robust, private, and scalable Agentic AI solutions.
<img width="1901" height="997" alt="Screenshot 2026-01-21 153101" src="https://github.com/user-attachments/assets/62ec0d2f-1ffa-4532-a3c2-084058631e24" />

