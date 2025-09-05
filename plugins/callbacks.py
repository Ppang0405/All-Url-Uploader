"""Module for handling Telethon callback queries"""

import logging
from telethon import events
from bot import bot
from plugins.dl_button import ddl_call_back
from plugins.button import youtube_dl_call_back
from plugins.script import Translation

# Set up logging configuration
logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@bot.on(events.CallbackQuery())
async def button(event):
    if event.data == b"home":
        await event.edit(
            text=Translation.START_TEXT.format(event.sender.first_name),
            buttons=Translation.START_BUTTONS,
        )
    elif event.data == b"help":
        await event.edit(
            text=Translation.HELP_TEXT,
            buttons=Translation.HELP_BUTTONS,
        )
    elif event.data == b"about":
        await event.edit(
            text=Translation.ABOUT_TEXT,
            buttons=Translation.ABOUT_BUTTONS,
        )
    elif b"close" in event.data:
        await event.delete()
    elif b"|" in event.data:
        await youtube_dl_call_back(bot, event)
    elif b"=" in event.data:
        await ddl_call_back(bot, event)
    else:
        await event.delete()
