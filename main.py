import sys
import logging
from core.brain import VintroBrain
from config.init_db import initialize_database
from utils.dependency_checker import check_dependencies

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger("Vintro")

def main():
    logger.info("Starting Vintro AI System...")
    
    try:
        # -1. Check Dependencies
        if not check_dependencies():
            logger.warning("Starting Vintro AI with missing dependencies. Some features may be unstable.")
        
        # 0. Initialize Database
        initialize_database()
        print("Vintro database initialized")
        
        # 1. Initialize the Vintro Brain system
        brain = VintroBrain()
        
        logger.info("Vintro AI is online. Type 'exit' or 'quit' to stop.")
        
        # 2. Start a command line interface
        while True:
            # 3. Allow user to ask questions
            try:
                question = input("\nVintro AI > ")
                
                if question.lower() in ["exit", "quit"]:
                    logger.info("Shutting down Vintro AI...")
                    break
                
                if not question.strip():
                    continue

                # 4. Pass the question into the AI processing pipeline
                response = brain.process_query(question)
                
                # 5. Print the final answer
                print(f"\n[Response]: {response}")
                
            except KeyboardInterrupt:
                logger.info("\nInterrupted by user. Shutting down...")
                break
            except Exception as e:
                logger.error(f"Error processing question: {e}")

    except Exception as e:
        logger.critical(f"Failed to start Vintro AI: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
