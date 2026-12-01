from dotenv import load_dotenv
import os

load_dotenv()

db_password = os.getenv("DATABASE_PASSWORD")
api_key = os.getenv("OPENWEATHERMAP_API_KEY")
print(api_key)