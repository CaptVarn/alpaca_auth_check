import requests
import hmac
import hashlib
import time
import base64
import json

# Configuration
API_KEY = 
API_SECRET = 
API_URL = 'https://paper-api.alpaca.markets/v2/'  # Example endpoint

# Generate HMAC signature (if required)
def generate_signature(secret, payload):
    return hmac.new(secret.encode('utf-8'), payload.encode('utf-8'), hashlib.sha256).hexdigest()

# API request function
def check_api_auth():
    timestamp = str(int(time.time()))
    payload = f'timestamp={timestamp}'  # Adjust payload to match API spec
    signature = generate_signature(API_SECRET, payload)

    headers = {
        'API-Key': API_KEY,
        'Signature': signature,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.get(f'{API_URL}?{payload}', headers=headers)
        response_data = response.json()

        if response.status_code == 200 and response_data.get('authenticated', False):
            print("Authentication successful.")
        else:
            print("Authentication failed.", response_data)
    except Exception as e:
        print(f"Error during authentication: {e}")

if __name__ == '__main__':
    check_api_auth()
