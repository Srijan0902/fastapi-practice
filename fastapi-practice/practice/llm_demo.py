from google import genai

client = genai.Client()   # key environment se khud utha lega

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="FastAPI kya hai? 2 line me Hinglish me batao"
)
print(response.text)