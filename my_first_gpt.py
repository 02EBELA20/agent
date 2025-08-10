import openai

# აქ უნდა ჩაანაცვლოთ 'YOUR_API_KEY' თქვენი უსაფრთხოდ შენახული გასაღებით
client = openai.OpenAI(api_key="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")

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini", # შეგიძლიათ გამოიყენოთ სხვა მოდელიც, მაგალითად "gpt-3.5-turbo"
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "რა არის ხელოვნური ინტელექტი?"}
        ]
    )

    # პასუხის დაბეჭდვა
    print(response.choices[0].message.content)

except Exception as e:
    print(f"An error occurred: {e}")