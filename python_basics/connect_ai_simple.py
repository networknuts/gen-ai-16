from dotenv import load_dotenv
from openai import OpenAI

# STEP 1: LOAD THE .ENV FILE
load_dotenv()

# STEP 2: MAKING THE LLM CALL
client = OpenAI()
# IMPORTANT: OPENAI AUTOMATICALLY READS THE OPENAI_API_KEY ENV VARIABLE
response = client.responses.create(
    model="gpt-6.1-sol",
    input="what is the capital of India?"
)
print(response.output_text)