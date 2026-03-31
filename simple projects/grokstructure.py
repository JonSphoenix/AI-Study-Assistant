from groq import Groq

client = Groq(api_key="your-api-key-here")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": "Say hello in one sentence"}
    ]
)

print(response.choices[0].message.content)