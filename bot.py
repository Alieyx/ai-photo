import os
import discord
from discord.ext import commands
from config import TOKEN
from logic import api

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)
bot.remove_command("help")

@bot.event
async def on_ready():
    print("bot hazır!")

@bot.command()
async def start(ctx):
    await ctx.send("Bir şey yaz, görsel üreteyim. '!help'")

@bot.command()
async def help(ctx):
    await ctx.send("Sohbete prompt yaz, resim atıp sileyim.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith("."):
        await bot.process_commands(message)
        return

    prompt = message.content.strip()
    if not prompt:
        return

    status = await message.channel.send("Görüntü üretiliyor...")

    path = None
    try:
        path = api.download_image(prompt)
        await message.channel.send(file=discord.File(path, "generated_image.jpg"))
        await status.delete()
    finally:
        if path and os.path.exists(path):
            os.remove(path)
        await bot.change_presence(activity=None)

bot.run(TOKEN)
