from dotenv import load_dotenv
from openai import OpenAI 

def ask_question(question):
    load_dotenv()
    client = OpenAI()
    response = client.responses.create(
        model="gpt-6.1-sol",
        input=question
    )
    return response.output_text

result1 = ask_question("how to make a cup of tea?")
result2 = ask_question("what is the capital of india?")
print(result1)
print(result2)