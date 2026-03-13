import logging
from typing import List, Dict, Any, Optional

class AgentManager:
    """
    Orchestrates multiple specialized agents to solve complex objectives.
    Acts as the central coordination layer for the agent ecosystem.
    """
    def __init__(self, research_agent=None, task_agent=None, reasoning_engine=None):
        self. agents = {
            "research": research_agent,
            "task": task_agent,
            "reasoning": reasoning_engine
        }
        logging.info(f"AgentManager initialized with agents: {list(self.agents.keys())}")

    def assign_agent(self, task_description: str) -> str:
        """
        Determines the best agent for a given task description.
        """
        task_lower = task_description.lower()
        if any(w in task_lower for w in ["research", "find", "search", "discover"]):
            return "research"
        elif any(w in task_lower for w in ["reason", "think", "compare", "evaluate"]):
            return "reasoning"
        else:
            return "task"

    def coordinate_agents(self, roadmap: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Distributes tasks to appropriate agents and collects their outputs.
        """
        logging.info(f"AgentManager: Coordinating {len(roadmap)} tasks across agents...")
        outputs = []
        
        for step in roadmap:
            task_name = step.get("task", "")
            agent_type = self.assign_agent(task_name)
            agent = self.agents.get(agent_type)
            
            logging.info(f"AgentManager: Assigning '{task_name}' to {agent_type} agent.")
            
            # Coordination logic: If agent exists, execute. Otherwise, fallback.
            if agent and hasattr(agent, "execute_task"):
                result = agent.execute_task(step)
            elif agent_type == "research" and agent:
                # Specialized logic for research agent if it differs
                result = {"task": task_name, "result": "Research data gathered."}
            else:
                result = {"task": task_name, "result": f"Task executed by generic {agent_type} handler."}
                
            outputs.append(result)
            
        return outputs

    def merge_agent_outputs(self, outputs: List[Dict[str, Any]]) -> str:
        """
        Combines outputs from multiple agents into a unified context string.
        """
        logging.info("AgentManager: Merging multi-agent outputs into global context...")
        merged_report = "--- MULTI-AGENT INTELLIGENCE REPORT ---\n"
        for i, out in enumerate(outputs):
            merged_report += f"[Step {i+1} - {out.get('task')}]: {out.get('result')}\n"
            
        return merged_report

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    manager = AgentManager()
    sample_tasks = [
        {"task": "Research competitor pricing"},
        {"task": "Evaluate market trends"},
        {"task": "Format data into table"}
    ]
    coordinated_outputs = manager.coordinate_agents(sample_tasks)
    print(f"\nMerged Report:\n{manager.merge_agent_outputs(coordinated_outputs)}")
