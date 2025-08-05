import discord
import asyncio
import os
from sites import ebay
from alerts.discord_alert import send_alert

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

intents = discord.Intents.default()
client = discord.Client(intents=intents)

cards_to_watch = [
    "Pikachu 1ère édition",
    "Dracaufeu holographique",
    "Mewtwo EX"
]

@client.event
async def on_ready():
    print(f"✅ Bot connecté : {client.user}")
    await surveiller_cartes()

async def surveiller_cartes():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)
    envoyees = set()

    while True:
        for card in cards_to_watch:
            try:
                results = ebay.check_ebay(card)
                for result in results:
                    key = result["title"] + result["price"]
                    if key not in envoyees:
                        await send_alert(channel, result)
                        envoyees.add(key)
            except Exception as e:
                print("❌ Erreur :", e)

        await asyncio.sleep(600)

client.run(TOKEN)
