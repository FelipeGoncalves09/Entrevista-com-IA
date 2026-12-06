from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

print("antes")
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="qual o melhor modelo para respostas mais rapidas em chamadas pra vc?"
)
print("depois")

print(interaction.output_text)