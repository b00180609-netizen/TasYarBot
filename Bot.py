from rubka import Robot, Message
import random

TOKEN = ""

bot = Robot(token=TOKEN)

@bot.on_message()
async def dice(bot: Robot, message: Message):
    if message.text and message.text.strip() == "تاس":
        number = random.randint(1, 6)
        await message.reply(f"🎲 تاس افتاد روی: {number}")

print("🎲 TasYar started!")
bot.run()
