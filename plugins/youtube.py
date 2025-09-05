import os
import asyncio

from youtube_dl import YoutubeDL
from telethon import events
from bot import bot
from config import Config
from plugins.functions.help_ytdl import get_file_extension_from_url, get_resolution
YTDL_REGEX = r"^((?:https?:)?\/\/)"


@bot.on(events.CallbackQuery(pattern=b"^ytdl_audio$"))
async def callback_query_ytdl_audio(event):
    try:
        url = event.message.reply_to_message.text
        ydl_opts = {
            "format": "bestaudio",
            "outtmpl": "%(title)s - %(extractor)s-%(id)s.%(ext)s",
            "writethumbnail": True,
        }
        with YoutubeDL(ydl_opts) as ydl:
            message = event
            await message.reply("🔄 Processing...")
            info_dict = ydl.extract_info(url, download=False)
            # download
            await event.edit("**Downloading audio...**")
            ydl.process_info(info_dict)
            # upload
            audio_file = ydl.prepare_filename(info_dict)
            task = asyncio.create_task(send_audio(message, info_dict, audio_file))
            while not task.done():
                await asyncio.sleep(3)
                # Telethon doesn't have chat actions in the same way
            await event.edit("✅ Upload complete!")
    except Exception as e:
        await event.respond(f"Error: {e}")
    await event.message.reply_to_message.delete()
    await event.message.delete()


async def send_audio(message, info_dict, audio_file):
    basename = audio_file.rsplit(".", 1)[-2]
    if info_dict["ext"] == "webm":
        audio_file_weba = f"{basename}.weba"
        os.rename(audio_file, audio_file_weba)
        audio_file = audio_file_weba
    thumbnail_url = info_dict["thumbnail"]
    thumbnail_file = f"{basename}.{get_file_extension_from_url(thumbnail_url)}"
    download_location = f"{Config.DOWNLOAD_LOCATION}/{message.sender.id}.jpg"
    thumb = download_location if os.path.isfile(download_location) else None
    webpage_url = info_dict["webpage_url"]
    title = info_dict["title"] or ""
    caption = f'<b><a href="{webpage_url}">{title}</a></b>'
    duration = int(float(info_dict["duration"]))
    performer = info_dict["uploader"] or ""
    await message.respond(
        file=audio_file,
        message=caption,
        duration=duration,
        performer=performer,
        title=title,
        parse_mode='html',
        thumb=thumb,
    )

    os.remove(audio_file)
    os.remove(thumbnail_file)


async def send_video(message, info_dict, video_file):
    basename = video_file.rsplit(".", 1)[-2]
    thumbnail_url = info_dict["thumbnail"]
    thumbnail_file = f"{basename}.{get_file_extension_from_url(thumbnail_url)}"
    download_location = f"{Config.DOWNLOAD_LOCATION}/{message.sender.id}.jpg"
    thumb = download_location if os.path.isfile(download_location) else None
    webpage_url = info_dict["webpage_url"]
    title = info_dict["title"] or ""
    caption = f'<b><a href="{webpage_url}">{title}</a></b>'
    duration = int(float(info_dict["duration"]))
    width, height = get_resolution(info_dict)
    await message.respond(
        file=video_file,
        message=caption,
        duration=duration,
        width=width,
        height=height,
        parse_mode='html',
        thumb=thumb,
    )

    os.remove(video_file)
    os.remove(thumbnail_file)


@bot.on(events.CallbackQuery(pattern=b"^ytdl_video$"))
async def callback_query_ytdl_video(event):
    try:
        url = event.message.reply_to_message.text
        ydl_opts = {
            "format": "best[ext=mp4]",
            "outtmpl": "%(title)s - %(extractor)s-%(id)s.%(ext)s",
            "writethumbnail": True,
        }
        with YoutubeDL(ydl_opts) as ydl:
            message = event
            await message.reply("🔄 Processing...")
            info_dict = ydl.extract_info(url, download=False)
            # download
            await event.edit("**Downloading video...**")
            ydl.process_info(info_dict)
            # upload
            video_file = ydl.prepare_filename(info_dict)
            task = asyncio.create_task(send_video(message, info_dict, video_file))
            while not task.done():
                await asyncio.sleep(3)
            await event.edit("✅ Upload complete!")
    except Exception as e:
        await event.respond(f"Error: {e}")
    await event.message.reply_to_message.delete()
    await event.message.delete()
