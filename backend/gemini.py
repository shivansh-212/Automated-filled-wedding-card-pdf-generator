from google import genai

# Initialize the client (automatically detects the GEMINI_API_KEY variable)
client = genai.Client()

# Generate text using the recommended default model
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="generate a video for coding."
)

print(response.text)
