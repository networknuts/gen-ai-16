import requests
import os 
from dotenv import load_dotenv

# LOADING THE .ENV FILE CONTENT
load_dotenv()

# SETTING THE API KEY VARIABLE
owm_key = os.getenv("OPENWEATHERMAP_API_KEY")

# SIMPLE VARIABLES
country_code = input("Enter your country code: ")
zip_code = input("Enter your zip code: ")

# CREATING THE URL
owm_url = f"https://api.openweathermap.org/data/2.5/weather?zip={zip_code},{country_code}&appid={owm_key}"

# CONNECTING TO THE URL
response = requests.get(owm_url)
result = response.json()

# PRINTING THE RESPONSE
print(result)