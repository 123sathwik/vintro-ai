import time

class ResponseStreamer:
    """
    Simulates a word-by-word streaming response for Vintro AI.
    """
    def stream(self, text):
        words = text.split()
        streamed = ""
        for word in words:
            streamed += word + " "
            yield streamed
            time.sleep(0.02)
