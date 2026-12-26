import discord
from discord.ext import commands
from config import TOKEN
import os 
from logic import api
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("bot hazır!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return 
    prompt = message.content
    file_path =api.download_image(prompt)
    with open(file_path, "rb") as photo:
        await message.channel.send(file = discord.File(photo, "generated_image.jpg"))
    os.remove(file_path)
    
bot.run(TOKEN)