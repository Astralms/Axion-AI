import os
import random
import discord
from discord import app_commands
from discord.ext import commands
import openai

# ========== CONFIG ==========
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
openai.api_key = os.getenv("OPENAI_API_KEY")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ========== READY ==========
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Synced {len(synced)} slash commands")
    except Exception as e:
        print(f"❌ Slash sync error: {e}")

# ========== BASIC /ping ==========
@bot.tree.command(name="ping", description="Check if bot is alive")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong!")

# ========== SMART /ask ==========
@bot.tree.command(name="ask", description="Ask the AI a question")
@app_commands.describe(question="Your question")
async def ask(interaction: discord.Interaction, question: str):
    await interaction.response.defer()
    try:
        resp = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful Discord bot."},
                {"role": "user", "content": question}
            ]
        )
        await interaction.followup.send(resp.choices[0].message.content)
    except Exception as e:
        await interaction.followup.send(f"⚠️ Error: {e}")

# ========== SMART /summarize ==========
@bot.tree.command(name="summarize", description="Summarize a block of text")
@app_commands.describe(text="Text to summarize")
async def summarize(interaction: discord.Interaction, text: str):
    await interaction.response.defer()
    try:
        resp = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert summarizer."},
                {"role": "user", "content": f"Summarize this:\n{text}"}
            ]
        )
        await interaction.followup.send(resp.choices[0].message.content)
    except Exception as e:
        await interaction.followup.send(f"⚠️ Error: {e}")

# ========== SMART /quote ==========
@bot.tree.command(name="quote", description="Get a random motivational quote")
async def quote(interaction: discord.Interaction):
    quotes = [
        "✨ Stay hungry, stay foolish.",
        "🚀 Keep pushing forward, no matter what.",
        "💡 Small steps every day = big changes.",
        "🔥 Don’t let yesterday take up too much of today."
    ]
    await interaction.response.send_message(random.choice(quotes))

# ========== SMART /define ==========
@bot.tree.command(name="define", description="Define any word quickly")
@app_commands.describe(word="Word to define")
async def define(interaction: discord.Interaction, word: str):
    await interaction.response.defer()
    try:
        resp = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a dictionary."},
                {"role": "user", "content": f"Define the word: {word}"}
            ]
        )
        await interaction.followup.send(resp.choices[0].message.content)
    except Exception as e:
        await interaction.followup.send(f"⚠️ Error: {e}")

# ========== FUN /roast ==========
@bot.tree.command(name="roast", description="Get a playful roast")
@app_commands.describe(user="Who to roast")
async def roast(interaction: discord.Interaction, user: str):
    roasts = [
        f"{user}, you bring everyone together… mostly because Wi-Fi drops when you talk 😅",
        f"{user}, if sarcasm was an Olympic sport, you'd still be in training.",
        f"{user}, you’re proof that even AI can’t predict everything. 😂"
    ]
    await interaction.response.send_message(random.choice(roasts))

# ========== FUN /meme ==========
@bot.tree.command(name="meme", description="Get a random meme")
async def meme(interaction: discord.Interaction):
    memes = [
        "https://i.imgflip.com/30b1gx.jpg",
        "https://i.imgflip.com/4/4t0m5.jpg",
        "https://i.imgflip.com/1bij.jpg"
    ]
    await interaction.response.send_message(random.choice(memes))

# ========== IMAGE GENERATION /image ==========
@bot.tree.command(name="image", description="Generate an image from a prompt")
@app_commands.describe(prompt="Describe the image you want")
async def image(interaction: discord.Interaction, prompt: str):
    await interaction.response.defer()
    try:
        img = openai.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )
        url = img.data[0].url
        await interaction.followup.send(url)
    except Exception as e:
        await interaction.followup.send(f"⚠️ Error: {e}")

# ========== START BOT ==========
if __name__ == "__main__":
    if not DISCORD_TOKEN or not openai.api_key:
        raise RuntimeError("Set DISCORD_TOKEN and OPENAI_API_KEY environment variables first.")
    bot.run(DISCORD_TOKEN)
