import time
import random

def main(event):
    try:
        # Get Event ID (adjust property name if needed)
        event_id = event["inputFields"].get("event_id")

        # Current timestamp (seconds)
        timestamp = int(time.time())

        # Generate random 4-digit number
        random4 = random.randint(1000, 9999)

        # Build registration code
        registration_code = f"EVT-{event_id}-{timestamp}-{random4}"

        return {
            "outputFields": {
                "registration_code": registration_code
            }
        }

    except Exception as e:
        raise Exception(f"Code generation failed: {str(e)}")
