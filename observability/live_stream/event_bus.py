import time
from queue import Queue

"""
Pipeline Event Format:
{
    "stage": "stage_name",
    "status": "running | completed",
    "timestamp": float
}
"""

event_queue = Queue()

def publish_event(event):
    event_queue.put(event)

def get_events():
    events = []
    while not event_queue.empty():
        events.append(event_queue.get())
    return events
