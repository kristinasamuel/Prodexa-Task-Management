import os
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

def publish_event(pubsub_name: str, topic_name: str, event_data: Dict[str, Any]):
    """
    DAPR is disabled to optimize performance and prevent timeouts.
    This function is now a no-op.
    """
    # Simply log and return to avoid any network overhead
    # logger.info(f"DAPR Event (Skipped): {event_data.get('eventType', 'unknown')}")
    pass
