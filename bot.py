import requests
import time
from telegram import Bot
from telegram.ext import Updater, CommandHandler

# -------- CONFIG --------
TOKEN = "8346418494:AAG1LxWI7RjwRe5QMz-PtZyJyxXcae8iaLw"   # From BotFather
CHAT_ID = "8278315467"            # Where bot sends messages
SERVER_IP = "gooaat.falixsrv.me"      # Your FalixNodes SMP IP
SERVER_PORT = 25565                 # Default Minecraft port
PING_INTERVAL = 300                  # Seconds between auto-pings
# -----------------------

bot = Bot(token=TOKEN)

# Telegram command: /start
def start(update, context):
    update.message.reply_text("SMP Bot is running!")

# Telegram command: /status
def status(update, context):
    try:
        r = requests.get(f"https://api.mcsrvstat.us/2/{SERVER_IP}")
        info = r.json()
        if info['online']:
            update.message.reply_text(
                f"Server is online ? {info['players']['online']}/{info['players']['max']} players"
            )
        else:
            update.message.reply_text("Server is offline ?")
    except Exception as e:
        update.message.reply_text(f"Error checking server: {e}")

# Set up updater for Telegram commands
updater = Updater(TOKEN)
updater.dispatcher.add_handler(CommandHandler("start", start))
updater.dispatcher.add_handler(CommandHandler("status", status))

# Start Telegram bot in background
updater.start_polling()

# Auto-ping SMP to keep it awake
while True:
    try:
        requests.get(f"https://api.mcsrvstat.us/2/{SERVER_IP}")
    except:
        pass
    time.sleep(PING_INTERVAL)
