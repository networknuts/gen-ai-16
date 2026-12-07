from dotenv import load_dotenv
from openai import OpenAI

# STEP 0: READ SYSTEM PROMPT & ASK FOR USER QUERY
f = open("good_format_prompt.txt","r")
system_prompt = f.read()
f.close()

human_query = input("Enter your query: ")

# STEP 1: LOAD THE .ENV FILE
load_dotenv()

# STEP 2: MAKING THE LLM CALL
client = OpenAI()
# IMPORTANT: OPENAI AUTOMATICALLY READS THE OPENAI_API_KEY ENV VARIABLE
response = client.responses.create(
    model="gpt-6.1-sol",
    instructions=system_prompt,
    input=human_query
)
print(response.output_text)