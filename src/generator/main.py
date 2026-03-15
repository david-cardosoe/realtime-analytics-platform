import json 
import random
import uuid
from datetime import datetime
from src.generator.products import get_random_product
from src.generator.users import get_random_user

""" Single event layout
event = {
    "event_id": "evt_001",
    "event_type": "page_view",
    "timestamp": datetime.now().isoformat(),
    "user_id": "user_123",
    "page": "/home"
}
"""

# Possible vaues for our events
EVENT_TYPES = ["page_view", "product_view", "add_to_cart", "purchase"]
PAGES = ["/home", "/products", "/cart", "/checkout", "/about"]

# Generate a random event
def generate_event():

    event_type = random.choice(EVENT_TYPES)
    user = get_random_user()

    return {
        "event_id": f"evt_{uuid.uuid4().hex[:12]}",
        "event_type": event_type,
        "timestamp": datetime.now().isoformat(),
        "user_id": user["user_id"],
        "device_type": user["device_type"],
        "country": user["country"],
        "city": user["city"],
        "page": random.choice(PAGES),
        "product": get_random_product() if event_type in ["product_view", "add_to_cart"] else None
    }

for i in range(5):
    event = generate_event()
    print(json.dumps(event))