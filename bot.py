import discord
import base64
import asyncio
from io import BytesIO
from ai import generate_reve_image 

DISCORD_TOKEN = "Token Anda"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot login sebagai {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!image"):
        prompt = message.content.replace("!image", "").strip()

        if not prompt:
            await message.channel.send("Masukkan prompt setelah !image")
            return

        await message.channel.send("⏳ Sedang membuat gambar...")

        # Jalankan function dari ai.py
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            generate_reve_image,
            prompt
        )

        if not result:
            await message.channel.send("❌ Gagal membuat gambar")
            return

        if result.get("image"):
            try:
                image_bytes = base64.b64decode(result["image"])
                file = discord.File(BytesIO(image_bytes), filename="hasil.png")

                await message.channel.send(
                    content=f"✅ Gambar untuk:\n`{prompt}`",
                    file=file
                )
            except Exception as e:
                print(e)
                await message.channel.send("❌ Gagal memproses gambar")
        else:
            await message.channel.send("⚠️ API tidak mengembalikan gambar")

client.run(DISCORD_TOKEN)
