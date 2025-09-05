from telethon import events
from bot import bot
from plugins.script import Translation


@bot.on(events.NewMessage(pattern='/start', incoming=True, func=lambda e: e.is_private))
async def start_bot(event):
    await event.respond(
        Translation.START_TEXT.format(event.sender.first_name),
        buttons=Translation.START_BUTTONS,
        link_preview=False,
    )


@bot.on(events.NewMessage(pattern='/help', incoming=True, func=lambda e: e.is_private))
async def help_bot(event):
    await event.respond(
        Translation.HELP_TEXT,
        buttons=Translation.HELP_BUTTONS,
        link_preview=False,
    )


@bot.on(events.NewMessage(pattern='/about', incoming=True, func=lambda e: e.is_private))
async def aboutme(event):
    await event.respond(
        Translation.ABOUT_TEXT,
        buttons=Translation.ABOUT_BUTTONS,
        link_preview=False,
    )
