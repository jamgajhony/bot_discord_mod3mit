from dotenv import load_dotenv
from openai import OpenAI #OpenAI library
import discord #Discord library
import os

# Load environment variables from .env file
load_dotenv()

# set openai api key
OPENAI_KEY = os.getenv('OPENAI_KEY')
oa_client = OpenAI(api_key=OPENAI_KEY)

#ask openai - respond like a boss CEO Finance
def call_openai(question):
    completion = oa_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Responda como um CEO arrojado de uma fintech brasileira as perguntas:{question}. Seja direto, com frases de efeito típicas de um CEO com reflexões inteligentes e problemas complexos explicados de forma simples."},
        ]
    )
    resposta = completion.choices[0].message.content
    print(resposta)
    return resposta

# Set up intents
intents = discord.Intents.default()
intents.message_content = True  # Ensure that your bot can read message content

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

    if message.content.startswith('$question'):
        print(f"Message: {message.content}")                
        message_content = message.content.split("$question")[1]
        print(f"Question: {message_content}")    
        response = call_openai(message_content)    
        print(f"Assistant: {response}")    
        print("---")
        await message.channel.send(response)

client.run(os.getenv('TOKEN'))
