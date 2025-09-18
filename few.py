from openai import OpenAI
client=OpenAI(
    api_key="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",
    base_url= "https://openrouter.ai/api/v1"
)
user_input= input("You: ")
reply= ""
response= client.chat.completions.create(
    model= "gpt-4o-mini", 
    messages= [{"role": "system","content": "You are expert translator."},
               {"role":"user","content":"English: Good Moring\n French: Bonjour"}, 
               {"role": "user", "content": f"English: {user_input}\nFrench: "}]
    )
reply = response.choices[0].message.content.strip()
print(f"Chatbot: {reply}\n")