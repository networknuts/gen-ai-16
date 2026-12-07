from dotenv import load_dotenv
from openai import OpenAI

# STEP 0: ASK FOR USER QUERY
human_query = input("Enter your query: ")

# STEP 1: LOAD THE .ENV FILE
load_dotenv()

# STEP 2: MAKING THE LLM CALL
client = OpenAI()
# IMPORTANT: OPENAI AUTOMATICALLY READS THE OPENAI_API_KEY ENV VARIABLE
response = client.responses.create(
    model="gpt-6.1-sol",
    input=[
        {
            "role": "user",
            "content": "hi, my name is aryan."
        },
        {
            "role": "assistant",
            "content": "Hi Aryan! How can I help you today?"
        },
        {
            "role": "user",
            "content": human_query
        }
    ]
)
print(response.output_text)