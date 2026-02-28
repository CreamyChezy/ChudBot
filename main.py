import os

import discord, random
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

spaghetti = os.getenv('SPAGHETTI')
phoenix = os.getenv('PHOENIX')
tomka = os.getenv('TOMKA')
jackie = os.getenv('JACKIE')
melonr = os.getenv('MELONR')
ducky = os.getenv('DUCKY')

@bot.tree.context_menu(name="Translate")
async def translate(interaction: discord.Interaction, message: discord.Message):
    words = message.content.split()
    scrambled_words = []

    for word in words:
        char_list = list(word)
        random.shuffle(char_list)
        scrambled_words.append("".join(char_list))
    translated = " ".join(scrambled_words)
    await interaction.response.send_message(translated)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Synced Context Menu: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    print(f"User: {message.author} | ID: {message.author.id} | Content: '{message.content}'")

    if message.author.id == spaghetti:
        original_text = message.content
        char_list = list(original_text)
        random.shuffle(char_list)
        final_text = "".join(char_list)
        await message.reply(final_text, mention_author=False)

    if message.author.id == tomka:
        await message.add_reaction("🤓")

    if message.author.id == phoenix:
        await message.add_reaction("🫃")

    if message.author.id == jackie:
        await message.add_reaction("🤯")

    if message.author.id == melonr:
        await message.add_reaction("🇮🇱")

    if message.author.id == ducky:
        await message.add_reaction("🦆")

    await bot.process_commands(message)

if __name__ == "__main__":
    bot.run(TOKEN)