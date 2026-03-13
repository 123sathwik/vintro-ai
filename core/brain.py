import logging
import time
from core.router.model_router import route_query
from core.router.model_ensemble import ModelEnsemble
from core.router.model_optimizer import ModelOptimizer
from rag.retriever.retriever import RAGRetriever
from memory.conversation_memory.memory_engine import MemoryEngine
from core.accuracy_meter.accuracy_meter import AccuracyMeter
from core.verifier.verifier import AnswerVerifier
from core.reasoning.query_analyzer import QueryAnalyzer
from core.reasoning.self_corrector import SelfCorrector
from core.reasoning.deep_reasoner import DeepReasoner
from core.reasoning.tree_of_thought import TreeOfThought
from core.reasoning.knowledge_fusion import KnowledgeFusion
from core.reasoning.planner import TaskPlanner
from core.reasoning.goal_reasoner import GoalReasoner
from core.reasoning.decision_engine import DecisionEngine
from core.agents.task_agent import TaskAgent
from core.agents.agent_manager import AgentManager
from core.reasoning.context_compressor import ContextCompressor
from core.reasoning.answer_synthesizer import AnswerSynthesizer
from core.reasoning.retry_engine import RetryEngine
from core.learning.self_improvement import SelfImprovementEngine
from core.learning.adaptive_learning import AdaptiveLearning
from core.learning.continuous_learning import ContinuousLearningEngine
from core.search.deep_search import DeepSearch
from memory.knowledge_graph.graph_builder import KnowledgeGraphBuilder
from memory.learning.correction_learning import CorrectionLearner
from memory.long_term_memory.long_memory import LongTermMemory
from memory.working_memory.working_memory import WorkingMemory
from memory.knowledge_base.kb_manager import KnowledgeBaseManager
from evaluation.evaluator import AIEvaluator
from observability.token_tracker.tracker import TokenTracker
from observability.performance_metrics.model_metrics import ModelMetrics
from observability.live_stream.event_bus import publish_event

class VintroBrain:
    """
    Main coordinator for the Vintro AI system.
    Orchestrates the 11-step Intelligence Loop for high-fidelity reasoning.
    """
    def __init__(self):
        logging.info("Initializing Vintro Brain System Components...")
        
        # 1. Foundation Layers (Memory & Observability)
        self.evaluator = AIEvaluator()
        self.working_memory = WorkingMemory()
        self.long_term_memory = LongTermMemory()
        self.kb_manager = KnowledgeBaseManager()
        self.knowledge_graph = KnowledgeGraphBuilder()
        self.memory_manager = MemoryEngine()
        self.observability_tracker = TokenTracker()
        self.model_metrics = ModelMetrics()
        self.optimizer = ModelOptimizer(self.model_metrics)
        self.correction_learner = CorrectionLearner()
        self.improvement_engine = SelfImprovementEngine()
        self.adaptive_learning = AdaptiveLearning()
        self.continuous_learning = ContinuousLearningEngine()
        self.retry_engine = RetryEngine()
        
        # V2.0 Memory
        from memory.conversation.chat_history import ChatHistory
        self.chat_memory = ChatHistory()
        
        # 2. Intelligence Layers (Search & Reasoning)
        self.deep_search = DeepSearch(
            long_term_memory=self.long_term_memory, 
            kb_manager=self.kb_manager,
            knowledge_graph=self.knowledge_graph,
            memory_engine=self.memory_manager
        )
        self.rag_retriever = RAGRetriever()
        
        self.query_analyzer = QueryAnalyzer()
        self.deep_reasoner = DeepReasoner()
        self.tot = TreeOfThought()
        self.decision_engine = DecisionEngine()
        self.knowledge_fusion = KnowledgeFusion()
        self.planner = TaskPlanner()
        self.goal_reasoner = GoalReasoner()
        
        # 3. Agent Layer
        self.task_agent = TaskAgent(deep_search=self.deep_search, working_memory=self.working_memory)
        self.agent_manager = AgentManager(
            research_agent=None, # ResearchAgent to be fully integrated
            task_agent=self.task_agent,
            reasoning_engine=self.deep_reasoner
        )
        
        # 4. Output & Quality Layers
        self.ensemble = ModelEnsemble()
        self.context_compressor = ContextCompressor()
        self.synthesizer = AnswerSynthesizer()
        self.accuracy_meter = AccuracyMeter()
        self.answer_verifier = AnswerVerifier()
        self.self_corrector = SelfCorrector()
        
        # Pre-emptive routing (initial default)
        # self.router initialized via function in process_query
        
        logging.info("All Vintro Brain components loaded successfully.")

    def process_query(self, query: str) -> str:
        """
        Processes a user query through the 11-step Intelligence Loop.
        """
        print("[Vintro] Query received")
        publish_event({"stage": "query_received", "status": "completed", "timestamp": time.time(), "query": query})
        
        # V2.0 Chat Memory
        self.chat_memory.add_user_message(query)
        context_messages = self.chat_memory.get_context()
        logging.info(f"[Memory] Conversation Context: {context_messages}")

        # Tool Execution Engine
        from tools.tool_router import detect_and_run_tool
        tool_result = detect_and_run_tool(query)
        if tool_result:
            print(f"[Vintro] Tool execution result: {tool_result}")
            return tool_result
        
        # Autonomous Planning System
        from agents.planning.task_planner import create_plan
        from agents.planning.task_queue import TaskQueue
        from agents.planning.execution_agent import ExecutionAgent

        plan = create_plan(query)
        publish_event({"stage": "planning", "tasks": plan, "status": "running", "timestamp": time.time()})
        
        queue = TaskQueue()
        queue.add_tasks(plan)
        agent = ExecutionAgent()
        
        planning_results = []
        while True:
            task = queue.next_task()
            if not task:
                break
            result = agent.execute(task)
            planning_results.append(result)
            logging.info(f"[Planning] {result}")
        
        publish_event({"stage": "planning", "tasks": plan, "status": "completed", "timestamp": time.time()})
        
        # Multi-Agent Intelligence Architecture
        from agents.specialists.agent_manager import AgentManager
        agent_manager = AgentManager()
        agent_results = agent_manager.run_agents(query)
        self.working_memory.add_context("specialist_insights", agent_results)
        
        start_time = time.time()
        self.working_memory.clear_memory()
        self.working_memory.add_context("query", query)
        
        # 0. Route Query
        print("Routing query...")
        response = route_query(query)
        print("[Vintro] Model response generated")
        
        logging.info(f"--- Starting Intelligence Loop for Query: '{query}' ---")
        
        # 0. Analyze Goal
        logging.info("Step 0: Analyzing underlying user goal and strategic objective...")
        publish_event({"stage": "goal_reasoning", "status": "running", "timestamp": time.time()})
        goal_roadmap = self.goal_reasoner.reason_goal(query)
        self.working_memory.add_context("goal_roadmap", goal_roadmap)
        publish_event({"stage": "goal_reasoning", "status": "completed", "timestamp": time.time()})
        
        # 0.5 Multi-Agent Coordination
        logging.info("Step 0.5: Coordinating Roadmap via Multi-Agent Coordination System...")
        agent_outputs = self.agent_manager.coordinate_agents(goal_roadmap.get("task_roadmap", []))
        multi_agent_context = self.agent_manager.merge_agent_outputs(agent_outputs)
        self.working_memory.add_context("multi_agent_intelligence", multi_agent_context)
        
        # 1. Analyze query
        logging.info("Step 1: Analyzing query intent and complexity...")
        analysis = self.query_analyzer.analyze_query(query)
        self.working_memory.add_context("analysis", analysis)
        q_type = analysis["type"]
        complexity = analysis.get("complexity", 0)

        # 2. Retrieve context (Standard RAG)
        logging.info("Step 2: Retrieving standard RAG context...")
        publish_event({"stage": "rag_retrieval", "status": "running", "timestamp": time.time()})
        rag_context = self.rag_retriever.retrieve_context(query)
        self.working_memory.add_context("rag_context", rag_context)
        publish_event({"stage": "rag_retrieval", "status": "completed", "timestamp": time.time()})

        # 2.5 Live Internet Research
        if any(kw in query.lower() for kw in ["latest", "news", "current"]):
            logging.info("Step 2.5: Triggering Live Internet Research...")
            from tools.internet.research_agent import research_topic
            research_data = research_topic(query)
            # research_data is now a dict with 'summary' and 'sources'
            internet_context = research_data.get("summary", "")
            rag_context = f"{rag_context}\n\n[Internet Research Data]:\n{internet_context}"
            self.working_memory.add_context("internet_research", research_data.get("summary"))
            self.working_memory.add_context("internet_sources", research_data.get("sources", []))

        # 3. Deep search (Cross-domain retrieval)
        logging.info("Step 3: Performing Deep Search across all intelligence layers...")
        search_results = self.deep_search.perform_unified_search(query)
        self.working_memory.add_context("search_results", search_results)
        mem_context = search_results.get("memory_context", "")
        graph_data = search_results.get("graph_context", {})
        graph_context = str(graph_data.get("connections", "")) if isinstance(graph_data, dict) else ""
        lt_context = search_results.get("long_term_context", "")
        
        # Fusing all retrieved intelligence
        publish_event({"stage": "knowledge_fusion", "status": "running", "timestamp": time.time()})
        context = self.knowledge_fusion.fuse(query, rag_context, mem_context, graph_context, lt_context)
        self.working_memory.add_context("fused_context", context)
        publish_event({"stage": "knowledge_fusion", "status": "completed", "timestamp": time.time()})

        # 3.5 Context Compression (Optimization)
        logging.info("Step 3.5: Compressing and optimizing context density...")
        context = self.context_compressor.optimize(context)
        self.working_memory.add_context("optimized_context", context)

        # 4. Reasoning engine (Decomposition)
        logging.info("Step 4: Engaging Reasoning Engine for task decomposition...")
        reasoning_steps = self.deep_reasoner.generate_reasoning_steps(query, context)
        derivation = self.deep_reasoner.combine_steps(reasoning_steps)
        self.working_memory.add_context("reasoning_steps", reasoning_steps)

        # 5. Tree-of-thought exploration
        logging.info("Step 5: Exploring optimal reasoning paths via Tree-of-Thought...")
        publish_event({"stage": "tree_of_thought", "status": "running", "timestamp": time.time()})
        branches = self.tot.generate_branches(query, context) # Assume generate_branches exists or simulate
        best_path = self.decision_engine.select_best_option(branches)
        self.working_memory.add_context("tot_path", best_path)
        derivation = best_path.get("content", derivation)
        context = f"{context}\n\n[Reasoning Path: {best_path.get('path_name', 'Optimal')}]\n{derivation}"
        publish_event({"stage": "tree_of_thought", "status": "completed", "timestamp": time.time()})

        # 6. Model ensemble generation
        logging.info("Step 6: Generating and selecting optimal answer from Model Ensemble...")
        publish_event({"stage": "model_ensemble", "status": "running", "timestamp": time.time()})
        candidates = self.ensemble.generate_candidates(query, context)
        # Inject sources into candidates for synthesis
        sources = self.working_memory.retrieve_context("internet_sources") or []
        for cand in candidates:
            cand["sources"] = sources
            
        self.working_memory.add_context("ensemble_candidates", candidates)
        best_candidate = self.ensemble.select_best_answer(query, context, candidates)
        raw_answer = best_candidate.get("answer", "") if isinstance(best_candidate, dict) else best_candidate
        publish_event({"stage": "model_ensemble", "status": "completed", "timestamp": time.time()})

        # 7. Hallucination detection
        logging.info("Step 7: Executing Hallucination Detection and grounding checks...")
        publish_event({"stage": "hallucination_check", "status": "running", "timestamp": time.time()})
        verified_answer, v_conf = self.answer_verifier.verify_answer(query, context, raw_answer)
        publish_event({"stage": "hallucination_check", "status": "completed", "timestamp": time.time(), "score": v_conf})
        self.working_memory.add_context("hallucination_report", {"confidence": v_conf})

        # 8. Accuracy scoring
        logging.info("Step 8: Calculating operational accuracy and confidence metrics...")
        accuracy_score = self.accuracy_meter.calculate_score(query, [context], verified_answer)
        self.working_memory.add_context("accuracy_score", accuracy_score)
        
        # Self-Improvement Engine Hook
        from learning.self_improvement.performance_analyzer import PerformanceAnalyzer
        from learning.self_improvement.improvement_engine import ImprovementEngine
        from learning.self_improvement.strategy_updater import StrategyUpdater

        analyzer = PerformanceAnalyzer()
        issues = analyzer.analyze(accuracy_score, v_conf)
        
        engine = ImprovementEngine()
        improvement_actions = engine.suggest(issues)
        
        updater = StrategyUpdater()
        adjustment_report = updater.update(improvement_actions)
        
        publish_event({
            "stage": "self_improvement",
            "issues": issues,
            "actions": improvement_actions,
            "status": "completed",
            "timestamp": time.time()
        })
        
        # New: Autonomous improvement loop
        self.improvement_engine.analyze_failure(query, verified_answer, accuracy_score)

        # 9. Self correction
        logging.info("Step 9: Running Self-Correction loop for refined output...")
        corrected_answer = self.self_corrector.correct_answer(query, context, verified_answer, accuracy_score)
        self.working_memory.add_context("final_base_answer", corrected_answer)

        # 10. Answer synthesis
        logging.info("Step 10: Synthesizing and formatting the final polished response...")
        publish_event({"stage": "answer_generated", "status": "running", "timestamp": time.time()})
        model_answer = corrected_answer
        final_answer = self.synthesizer.synthesize_answer(best_candidate)
        logging.info(f"Final Answer: {final_answer[:200]}")
        
        # V2.0 Knowledge Graph Learning
        self.knowledge_graph.learn_from_text(final_answer)
        
        # V2.0 Chat Memory
        self.chat_memory.add_ai_message(final_answer)
        
        publish_event({"stage": "answer_generated", "status": "completed", "timestamp": time.time(), "length": len(final_answer)})

        # Safety Check
        if not final_answer:
            final_answer = "I couldn't generate a response. Please try again."

        print(f"\n[Response]: {final_answer}")

        # 11. Store interaction in memory
        logging.info("Step 11: Persisting interaction to Interaction Memory and Performance Logs...")
        self.memory_manager.store_interaction(query, corrected_answer)
        
        
        # Track Observability
        self.observability_tracker.track_tokens(query + final_answer, "total_IO")
        self.observability_tracker.track_latency(start_time, "Full_Pipeline")
        
        self.model_metrics.log_model_response(
            model_name=self.optimizer.select_best_model(q_type),
            accuracy=accuracy_score,
            tokens=len(final_answer.split()),
            latency=time.time() - start_time,
            hallucination=(v_conf < 0.6)
        )
        
        # Step 12: Adaptive Learning (Evolution)
        logging.info("Step 12: Updating Adaptive Learning and Continuous Learning models...")
        performance_metrics = {
            "accuracy": accuracy_score,
            "latency": time.time() - start_time,
            "confidence": v_conf
        }
        self.adaptive_learning.record_system_performance(query, final_answer, performance_metrics)
        
        # Cross-step meta-evolution
        current_params = self.adaptive_learning.get_current_params()
        optimized_params = self.continuous_learning.update_system_parameters(current_params)
        self.adaptive_learning.system_parameters = optimized_params
        self.continuous_learning.generate_improvement_tasks()
        
        # Step 13: Final Quality Evaluation
        logging.info("Step 13: Running final AI Evaluation Framework metrics...")
        eval_report = self.evaluator.evaluate_response(query, context, final_answer)
        self.working_memory.add_context("final_evaluation_report", eval_report)
        
        # Step 14: Autonomous Recovery (Retry)
        if eval_report.get("overall_score", 1.0) < 0.7:
            logging.info("Step 14: Low quality response detected. Triggering Autonomous Recovery (Retry Engine)...")
            # Determine failure type for targeted recovery (simplified logic)
            failure_type = "Hallucination" if v_conf < 0.6 else "Retrieval"
            final_answer = self.retry_engine.execute_recovery_strategy(query, context, failure_type)
            self.working_memory.add_context("retry_recovery_answer", final_answer)

        logging.info("--- Intelligence Loop Complete ---")
        return final_answer

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    brain = VintroBrain()
    print(brain.process_query("Explain the significance of RAG in large scale AI."))
