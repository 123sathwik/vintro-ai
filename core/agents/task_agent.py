import logging
from typing import Dict, Any, List, Optional

class TaskAgent:
    """
    Autonomous agent responsible for executing individual tasks by coordinating 
    intelligence retrieval and reasoning.
    """
    def __init__(self, deep_search=None, working_memory=None):
        self.deep_search = deep_search
        self.working_memory = working_memory
        logging.info("TaskAgent initialized and connected to intelligence layers.")

    def retrieve_required_information(self, task_description: str) -> Dict[str, Any]:
        """
        Gathers necessary context for a specific task using DeepSearch.
        """
        logging.info(f"TaskAgent: Retrieving info for task: '{task_description[:50]}'")
        if self.deep_search:
            return self.deep_search.perform_unified_search(task_description)
        return {"status": "No Search Engine"}

    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes a discrete task by gathering context and producing a result.
        """
        task_name = task.get("task", "Unknown Task")
        priority = task.get("priority", 0)
        
        logging.info(f"TaskAgent: Executing Task '{task_name}' (Priority: {priority})")
        
        # 1. Retrieve information
        context = self.retrieve_required_information(task_name)
        
        # 2. Simulate task execution/reasoning
        # In a real scenario, this might involve calling an LLM or a specialized tool.
        result = f"Completed {task_name} using retrieved intelligence."
        
        task_output = {
            "task": task_name,
            "status": "Completed",
            "result": result,
            "context_used": list(context.keys())
        }
        
        if self.working_memory:
            self.working_memory.add_context(f"task_result_{task_name.replace(' ', '_')}", task_output)
            
        return task_output

    def return_task_result(self, task_output: Dict[str, Any]) -> str:
        """
        Formats a task result into a readable summary.
        """
        return f"Task Result: {task_output.get('result')} | Status: {task_output.get('status')}"

    def run_roadmap(self, roadmap: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Orchestrates the execution of a full task roadmap.
        """
        results = []
        tasks = roadmap.get("task_roadmap", [])
        primary_goal = roadmap.get("primary_goal", "Unknown Goal")
        
        logging.info(f"TaskAgent: Starting Roadmap Execution for Goal: {primary_goal}")
        
        for task in tasks:
            result = self.execute_task(task)
            results.append(result)
            
        logging.info(f"TaskAgent: Roadmap execution complete for {len(results)} tasks.")
        return results

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Mocking components for standalone test
    agent = TaskAgent()
    test_roadmap = {
        "primary_goal": "Creation Goal",
        "task_roadmap": [
            {"task": "Step 1: Design", "priority": 1},
            {"task": "Step 2: Code", "priority": 2}
        ]
    }
    execution_results = agent.run_roadmap(test_roadmap)
    print(f"\nExecution Results:\n{execution_results}")
