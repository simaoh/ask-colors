import requests
import time

MOTOR_SERVER_URL = "http://192.168.1.72:8000/send_text"
#MOTOR_SERVER_URL = "http://127.0.0.1:8000/send_text"

def send_instruction(instruction):
    payload = {
        "text": instruction,
        "timestamp": int(time.time())  # current Unix timestamp in seconds
    }
    try:
        response = requests.post(MOTOR_SERVER_URL, json=payload, timeout=5)
        print(f"Sent {instruction}, got response: {response.text}")
        return response.text
    except requests.RequestException as e:
        print(f"Failed to send instruction: {e}")
        return None