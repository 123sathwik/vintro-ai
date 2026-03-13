from agents.specialists.research_agent import ResearchAgent
from agents.specialists.coding_agent import CodingAgent
from agents.specialists.reasoning_agent import ReasoningAgent
from agents.specialists.verification_agent import VerificationAgent
from observability.live_stream.event_bus import publish_event
import time

class AgentManager:
    """
    Coordinates multiple specialized agents to solve complex tasks.
    """
    def __init__(self):
        self.research = ResearchAgent()
        self.coding = CodingAgent()
        self.reasoning = ReasoningAgent()
        self.verifier = VerificationAgent()

    def run_agents(self, query):
        """
        Executes all specialized agents and aggregates their results.
        """
        publish_event({"stage": "multi_agent", "status": "running", "timestamp": time.time()})
        
        # execution of agents
        research_data = self.research.run(query)
        publish_event({"agent": "research", "status": "completed"})
        
        reasoning_output = self.reasoning.run(query)
        publish_event({"agent": "reasoning", "status": "completed"})
        
        code_output = self.coding.run(query)
        publish_event({"agent": "coding", "status": "completed"})
        
        verification = self.verifier.run(reasoning_output)
        publish_event({"agent": "verification", "status": "completed"})
        
        publish_event({"stage": "multi_agent", "status": "completed", "timestamp": time.time()})
        
        return {
            "research": research_data,
            "reasoning": reasoning_output,
            "code": code_output,
            "verification": verification
        }
