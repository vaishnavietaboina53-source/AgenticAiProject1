import os
from crewai import Agent, Crew, Process, Task, LLM # Add LLM here
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class Myproject1():
    # 1. Pull the model name directly from your .env file
    # If the .env is missing, it will default to llama3.2
    # model_from_env = os.getenv("MODEL", "ollama/llama3.2")
    local_llm = LLM(
        model="ollama/llama3.2:1b",
        # model=model_from_env,
        base_url="http://localhost:11434"
    )

    @agent
    def lesson_planner(self) -> Agent:
        return Agent(
            config=self.agents_config['lesson_planner'],
            llm=self.local_llm, # <--- Connect Ollama here
            verbose=True
        )

    @task
    def plan_lesson_task(self) -> Task:
        return Task(
            config=self.tasks_config['plan_lesson_task'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )



























