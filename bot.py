import os
import logging
from telethon import TelegramClient, __version__

from config import Config

logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

logging.getLogger("telethon").setLevel(logging.WARNING)

if not os.path.isdir(Config.DOWNLOAD_LOCATION):
    os.makedirs(Config.DOWNLOAD_LOCATION)

if not Config.BOT_TOKEN:
    logger.error("Please set BOT_TOKEN in config.py or as env var")
    quit(1)

if not Config.API_ID:
    logger.error("Please set API_ID in config.py or as env var")
    quit(1)

if not Config.API_HASH:
    logger.error("Please set API_HASH in config.py or as env var")
    quit(1)


bot = TelegramClient(
    "All-Url-Uploader",
    api_id=Config.API_ID,
    api_hash=Config.API_HASH,
).start(bot_token=Config.BOT_TOKEN)

bot.start()
logger.info("Bot has started.")
logger.info("**Bot Started**\n\n**Telethon Version:** %s", __version__)
logger.info("Developed by github.com/kalanakt Sponsored by www.netronk.com")
bot.run_until_disconnected()
logger.info("Bot Stopped ;)")
