"""import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# The genai library will automatically look for the GEMINI_API_KEY
# environment variable. You can also explicitly get it using os.getenv()
# and configure the client.
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in environment variables.")
else:
    # Configure the genai client with the API key
    genai.configure(api_key=api_key)

    try:
        # Create a GenerativeModel instance
        model = genai.GenerativeModel('gemini-2.5-flash') # or another model

        # Generate content (this is a function call, using parentheses)
        response = model.generate_content("Explain how environment variables work in Python in a few words.")

        # Print the response text
        print(response.text)

    except Exception as e:
        print(f"An error occurred: {e}")


"""