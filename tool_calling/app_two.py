import requests
import os 
from dotenv import load_dotenv
from openai import OpenAI 
import json 

# SETUP THE ENVIRONMENT
load_dotenv()
client = OpenAI()

# READ TOOL DESCRIPTION
f = open("weather_tool_description.txt","r")
weather_tool_description = f.read()
f.close()

f = open("order_tool_description.txt","r")
order_tool_description = f.read()
f.close()

# CREATE TOOL - GET WEATHER
def get_weather(zip_code):
    country_code = "in"
    owm_key = os.getenv("OPENWEATHERMAP_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},{country_code}&appid={owm_key}"
    response = requests.get(url)
    result = response.json()
    return result

# CREATE TOOL - GET ORDER
def get_order(user_id):
    url = f"http://localhost:8081/delivery/{user_id}"
    response = requests.get(url)
    result = response.json()
    return result 

# TOOL SCHEMA / TOOL BLUEPRINT
openai_tools = [
    {
        "type": "function",
        "name": "get_weather",
        "strict": False,
        "description": weather_tool_description,
        "parameters": {
            "type": "object",
            "properties": {
                "zip_code": {
                    "type": "string",
                    "description": "The zipcode of the location to get the weather of."
                },
            },
            "required": ["zip_code"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "get_order",
        "strict": False,
        "description": order_tool_description,
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "string",
                    "description": "The ID of the user to the order information for."
                },
            },
            "required": ["user_id"],
            "additionalProperties": False,
        },
    },
]

# ASK FOR CUSTOMER QUERY
human_query = input("Enter your query: ")

# MAKE THE FIRST LLM CALL
response = client.responses.create(
    model="gpt-6.1-sol",
    tools=openai_tools,
    #parallel_tool_calls=False,
    input=human_query
)

# LOGIC FOR TOOL EXECUTION
tool_output = []

for item in response.output:
    if item.type == "function_call":
        arguments = json.loads(item.arguments) # STR TO DICT 
        if item.name == "get_weather":
            result = get_weather(arguments['zip_code'])
            print("\nRAW FUNCTION OUTPUT\n")
            print(result)
            print("="*50)
        elif item.name == "get_order":
            result = get_order(arguments['user_id'])
            print("\nRAW FUNCTION OUTPUT\n")
            print(result)
            print("="*50)
        else:
            result = "unknown tool called"

        tool_output.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps({"result": result}) # DICT TO STR 
        })

# SECOND LLM CALL
final_response = client.responses.create(
    model="gpt-6.1-sol",
    input=tool_output,
    previous_response_id=response.id
)
print("\nAI GENERATED SUMMARY\n")
print(final_response.output_text)