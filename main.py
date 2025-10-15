import telebot
import os
import edge_tts
import asyncio
import re
from dotenv import load_dotenv

SAVE_DIR = "voices/voice.mp3"
if not os.path.exists("voices"):
    os.makedirs("voices")

load_dotenv()
API_TOKEN = os.environ.get("API_TOKEN")
bot = telebot.TeleBot(API_TOKEN)

def is_english(text):
    return bool(re.match(r'^[a-zA-Z0-9]*$', text))

@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    bot.reply_to(message,f"درود {message.chat.first_name} جان👋\nنوشته خود را بفرست تا من ان را برای تو بخوانم...")

async def TTS(text):
    voice = "en-US-AdamMultilingualNeural" if is_english(text) else "fa-IR-FaridNeural"
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(SAVE_DIR)

@bot.message_handler(func= lambda message: True)
def send_voice(message):
    try:
        asyncio.run(TTS(message.text))
        bot.send_voice(message.chat.id,open(SAVE_DIR,"rb"),reply_to_message_id= message.id)
        os.remove(SAVE_DIR)
    except:
        bot.reply_to(message,"نادرستی ای رخ داد.")

bot.infinity_polling()