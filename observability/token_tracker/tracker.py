import logging
import time
import tiktoken

class TokenTracker:
    """
    Tracks and logs system metrics like token usage and latency.
    """
    def __init__(self, model_encoding: str = "cl100k_base"):
        logging.info("Initializing TokenTracker...")
        try:
            self.encoding = tiktoken.get_encoding(model_encoding)
            logging.info(f"TokenTracker ready with encoding: {model_encoding}")
        except Exception as e:
            logging.error(f"Failed to load tiktoken encoding: {e}")
            self.encoding = None

    def track_tokens(self, text: str, label: str = "usage"):
        """
        Estimates and logs the number of tokens in the given text.
        """
        if not self.encoding:
            logging.warning("Encoding not loaded. Skipping token tracking.")
            return 0
            
        token_count = len(self.encoding.encode(text))
        logging.info(f"[Metrics] Token {label}: {token_count} tokens")
        return token_count

    def track_latency(self, start_time: float, label: str = "operation"):
        """
        Calculates and logs the time elapsed since start_time.
        """
        elapsed = time.time() - start_time
        logging.info(f"[Metrics] {label} Latency: {elapsed:.4f} seconds")
        return elapsed

if __name__ == "__main__":
    # Internal test
    logging.basicConfig(level=logging.INFO)
    tracker = TokenTracker()
    start = time.time()
    time.sleep(0.1) # Simulate work
    tracker.track_latency(start, "Test Job")
    tracker.track_tokens("Hello, this is a test of the Vintro Token Tracker.", "Test Input")
