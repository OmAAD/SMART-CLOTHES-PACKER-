import os


from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	ExaSearchTool
)






@CrewBase
class SmartPackingListAgentT11Crew:
    """SmartPackingListAgentT11 crew"""

    
    @agent
    def travel_weather_intelligence_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_weather_intelligence_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def intelligent_packing_advisor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["intelligent_packing_advisor"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def travel_checklist_auditor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_checklist_auditor"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
        
   

    
    @task
    def check_weather_task(self) -> Task:
        return Task(
            config=self.tasks_config["check_weather_task"],
            markdown=False,
            
            
        )
    
    @task
    def build_packing_list_task(self) -> Task:
        return Task(
            config=self.tasks_config["build_packing_list_task"],
            markdown=False,
            
            
        )
    
    @task
    def forgot_something_check_task(self) -> Task:
        return Task(
            config=self.tasks_config["forgot_something_check_task"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the SmartPackingListAgentT11 crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,


            manager_llm=LLM(model="openai/gpt-4o-mini"),


            chat_llm=LLM(model="openai/gpt-4o-mini"),
            
        )


