import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

response = client.models.generate_content(model="gemini-3.5-flash",contents="""Generate 10 test cases for a Login Page.
Include valid and invalid login scenarios.Follow this JSON template for every test case:
[
    {
        "id": "TC_001",
        "Scenario": "Login page",
        "title": "Verify valid credentials",
        "precondition": "",
        "test_data": "",
        "steps": "",
        "Expected result": "",
        "Actual Result": "Not Run"
    }
]
Return only valid JSON without additional text.
"""
)
print(response.text)