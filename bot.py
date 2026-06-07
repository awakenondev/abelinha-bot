import discord
from discord.ext import commands, tasks
from datetime import time
from zoneinfo import ZoneInfo
import os

TOKEN = os.getenv("TOKEN")
CANAL_ID = 1508898222548975756

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Reunião de Cassino - 14:55 Brasília
@tasks.loop(
    time=time(
        hour=14,
        minute=55,
        tzinfo=ZoneInfo("America/Sao_Paulo")
    )
)
async def reuniao_cassino():
    canal = bot.get_channel(CANAL_ID)

    if canal:
        await canal.send("🎰 Reunião de Cassino @everyone")


# Reunião de Portal - 20:55 Brasília
@tasks.loop(
    time=time(
        hour=20,
        minute=55,
        tzinfo=ZoneInfo("America/Sao_Paulo")
    )
)
async def reuniao_portal():
    canal = bot.get_channel(CANAL_ID)

    if canal:
        await canal.send("🌀 Reunião de Portal @everyone")


@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")

    canal = bot.get_channel(CANAL_ID)
    print(f"Canal encontrado: {canal}")

    if not reuniao_cassino.is_running():
        reuniao_cassino.start()

    if not reuniao_portal.is_running():
        reuniao_portal.start()


bot.run(TOKEN)