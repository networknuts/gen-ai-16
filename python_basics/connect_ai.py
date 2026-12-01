import requests
import os 
from dotenv import load_dotenv
import json

# STEP 1: LOAD THE .ENV FILE
load_dotenv()

# STEP 2: ASK FOR CUSTOMER PROMPT
human_query = input("Enter prompt: ")

# STEP 3: DECLARE THE OPENAI API KEY 
MY_OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# STEP 4: DECLARE THE OPENAI URL
OPENAI_URL = "https://api.openai.com/v1/responses"

# STEP 5: SET THE HEADERS
OPENAI_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {MY_OPENAI_API_KEY}"
}

# STEP 6: SET THE DATA / PAYLOAD
OPENAI_DATA = {
    "model": "gpt-6.1-sol",
    "input": human_query
}

# STEP 7: MAKE THE CONNECTION
response = requests.post(OPENAI_URL,headers=OPENAI_HEADERS,data=json.dumps(OPENAI_DATA))
print(response.json()['output'][0]['content'][0]['text'])