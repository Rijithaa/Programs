from openai import OpenAI
client=OpenAI(
    api_key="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",
    base_url= "https://openrouter.ai/api/v1"
)

user_input = input("You: ")

reply=""

response=client.chat.completions.create(
    model="mistralai/mistral-7b-instruct",
    messages=[{"role": "system", "content": "You are a helpful assistant"}, {"role": "user", "content": f"{user_input}\nThink step by step."}, {"role": "assistant", "content": reply}]
)

reply = response.choices[0].message.content.strip()
print(f"Chatbot: {reply}\n")