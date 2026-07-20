from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")

)
while True:
      user_input = input("you:")

      if user_input.lower() == "exit":
        print("Bye Balaji")
        break

      print(">>> Sending ONE request to Gemini...")

      response= client.models.generate_content(
        model="gemini-2.5-flash",
        contents= user_input
)

      
      print("Gemini:", response.text)
