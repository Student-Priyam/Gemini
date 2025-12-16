import google.generativeai as genai
from google.colab import userdata
KEY= userdata.get('GEMINI_API_KEY')
genai.configure(api_key=KEY)
model=genai.GenerativeModel("gemini-2.5-flash")
prompt="Generate the bubble sort code in java"
response=model.generate_content(prompt)
print(response.text)
