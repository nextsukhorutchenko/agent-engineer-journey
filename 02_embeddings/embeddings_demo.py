from openai import OpenAI

client = OpenAI()

text = "AI agents can plan and execute tasks."

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=text
)

print(len(response.data[0].embedding))
