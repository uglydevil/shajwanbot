import os
import time
from collections import defaultdict, deque
import discord
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
SPAM_LIMIT = 3
TIME_WINDOW = 3.0
WARNING_MESSAGE = "سپامی نەکەن مامۆستای عاجز نەکەن"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)
user_messages = defaultdict(deque)


@client.event
async def on_ready():
    print(f"Bot is online as {client.user}")


@client.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    now = time.monotonic()
    timestamps = user_messages[message.author.id]
    timestamps.append(now)

    while timestamps and (now - timestamps[0]) > TIME_WINDOW:
        timestamps.popleft()

    if len(timestamps) >= SPAM_LIMIT:
        timestamps.clear()
        await message.channel.send(WARNING_MESSAGE)


if not TOKEN:
    raise ValueError("DISCORD_TOKEN نەهاتییە دیتن د فایلی .env دا")

client.run(TOKEN)