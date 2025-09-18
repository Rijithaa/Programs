from openai import OpenAI
client=OpenAI(
    api_key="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",
    base_url= "https://openrouter.ai/api/v1"
)
while True:
    user_input = input("You: ") 
    if user_input.lower() in ["exit", "quit", "bye","see you later"]:
        print("Chatbot: Goodbye!")
        break
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful and friendly AI assistent."},
            {"role": "user","content": user_input}
        ]
    )
    reply = response.choices[0].message.content.strip()
    print(f"Chatbot: {reply}\n")