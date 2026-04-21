import time
import random

def main(event):
    try:
        # Getting Event ID 
        hs_object_id = event["inputFields"].get("hs_object_id")

        # Current timestamp (seconds)
        timestamp = int(time.time())

        # Generate random 4-digit number
        random4 = random.randint(1000, 9999)

        # Build registration code
        registration_code = f"EVT-{hs_object_id}-{timestamp}-{random4}"

        return {
            "outputFields": {
                "registration_code": registration_code
            }
        }

    except Exception as e:
        raise Exception(f"Code generation failed: {str(e)}")
