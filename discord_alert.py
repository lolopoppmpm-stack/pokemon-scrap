async def send_alert(channel, result):
    message = f"📢 **Nouvelle carte trouvée sur {result['site']} !**\n" \
              f"🃏 **{result['title']}**\n" \
              f"💰 {result['price']}**\n" \
              f"🔗 {result['link']}"
    await channel.send(message)
