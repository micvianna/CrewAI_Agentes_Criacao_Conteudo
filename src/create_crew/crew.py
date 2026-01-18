from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

import agentops
import os
from dotenv import load_dotenv
_ = load_dotenv()  # take environment variables from .env file
AGENTOPS_API_KEY = os.getenv("AGENTOPS_API_KEY")
agentops.init(api_key=AGENTOPS_API_KEY)

@CrewBase
class CreateCrew():
    """CreateCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def ai_architect(self) -> Agent:
        return Agent(
            config=self.agents_config['ai_architect'], # type: ignore[index]
            verbose=True
        )

    @agent
    def prompt_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['prompt_engineer'], # type: ignore[index]
            verbose=True
        )
    @agent
    def process_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['process_analyst'], # type: ignore[index]
            verbose=True
        )
    @agent
    def python_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['python_developer'], # type: ignore[index]
            verbose=True
        )
    @agent
    def qa_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_specialist'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def design_architecture_task(self) -> Task:
        return Task(
            config=self.tasks_config['design_architecture_task'], # type: ignore[index]
        )

    @task
    def craft_agents_file_task(self) -> Task:
        return Task(
            config=self.tasks_config['craft_agents_file_task'], # type: ignore[index]
            output_file='output/agents.yaml'
        )

    @task
    def define_operational_tasks_task(self) -> Task:
        return Task(
            config=self.tasks_config['define_operational_tasks_task'], # type: ignore[index]
            context=[self.design_architecture_task()],
            output_file='output/tasks.yaml'
        )

    @task
    def implement_orchestration_task(self) -> Task:
        return Task(
            config=self.tasks_config['implement_orchestration_task'], # type: ignore[index]
            context=[self.design_architecture_task(), 
                     self.craft_agents_file_task()],
            output_file='output/crew.py'
        )

    @task
    def final_validation_task(self) -> Task:
        return Task(
            config=self.tasks_config['final_validation_task'], # type: ignore[index]    
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CreateCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
