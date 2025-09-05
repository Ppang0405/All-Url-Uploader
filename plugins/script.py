from telethon.tl.custom import Button


class Translation:
    START_TEXT = """
Hi {}

I am Powerful Url Uploader Bot
"""

    HELP_TEXT = """

# Send me the Google Drive | ytdl | direct links.

# Select the desired option.

# Then be relaxed your file will be uploaded soon..
"""

    # give credit to developer

    ABOUT_TEXT = """
<b>♻️ My Name</b> : Url Uploader Bot

<b>🌀 Channel</b> : <a href="https://t.me/TMWAD">@TMWAD</a>

<b>🌺 Heroku</b> : <a href="https://heroku.com/">Heroku</a>

<b>📑 Language :</b> <a href="https://www.python.org/">Python 3.10.5</a>

<b>🇵🇲 Framework :</b> <a href="https://docs.telethon.dev/">Telethon</a>

<b>👲 Developer :</b> <a href="https://t.me/kinu6">@kinu6</a>

"""

    PROGRESS = """
🔰 Speed : {3}/s\n\n
🌀 Done : {1}\n\n
🎥 Tᴏᴛᴀʟ sɪᴢᴇ  : {2}\n\n
⏳ Tɪᴍᴇ ʟᴇғᴛ : {4}\n\n
"""
    ID_TEXT = """
🆔 Your Telegram ID 𝐢𝐬 :- <code>{}</code>
"""

    INFO_TEXT = """

 🤹 First Name : <b>{}</b>

 🚴‍♂️ Second Name : <b>{}</b>

 🧑🏻‍🎓 Username : <b>@{}</b>

 🆔 Telegram Id : <code>{}</code>

 📇 Profile Link : <b>{}</b>

 📡 Dc : <b>{}</b>

 📑 Language : <b>{}</b>

 👲 Status : <b>{}</b>
"""

    START_BUTTONS = [
        [Button.inline("❓ Help", b"help"), Button.inline("🦊 About", b"about")],
        [Button.inline("📛 Close", b"close")]
    ]
    HELP_BUTTONS = [
        [Button.inline("🏠 Home", b"home"), Button.inline("🦊 About", b"about")],
        [Button.inline("📛 Close", b"close")]
    ]
    ABOUT_BUTTONS = [
        [Button.inline("🏠 Home", b"home"), Button.inline("❓ Help", b"help")],
        [Button.inline("📛 Close", b"close")]
    ]
    BUTTONS = [
        [Button.inline("📛 Close", b"close")]
    ]
    FORMAT_SELECTION = "Now Select the desired formats"
    SET_CUSTOM_USERNAME_PASSWORD = """"""
    DOWNLOAD_START = "Trying to Download ⌛\n\n <i>{} </i>"
    UPLOAD_START = "<i>{} </i>\n\n📤 Uploading Please Wait "
    RCHD_TG_API_LIMIT = "Downloaded in {} seconds.\nDetected File Size: {}\nSorry. But, I cannot upload files greater than 2GB due to Telegram API limitations."
    AFTER_SUCCESSFUL_UPLOAD_MSG_WITH_TS = (
        "Dᴏᴡɴʟᴏᴀᴅᴇᴅ ɪɴ {} sᴇᴄᴏɴᴅs.\n\nTʜᴀɴᴋs Fᴏʀ Usɪɴɢ Mᴇ\n\nUᴘʟᴏᴀᴅᴇᴅ ɪɴ {} sᴇᴄᴏɴᴅs"
    )
    FF_MPEG_DEL_ETED_CUSTOM_MEDIA = "✅ Media cleared succesfully."
    CUSTOM_CAPTION_UL_FILE = ""
    NO_VOID_FORMAT_FOUND = "ERROR... <code>{}</code>"
    FREE_USER_LIMIT_Q_SZE = "Cannot Process, Time OUT..."
    SLOW_URL_DECED = """
    Gosh that seems to be a very slow URL. Since you were screwing my home,
    I am in no mood to download this file. Meanwhile, why don't you try this:==> https://shrtz.me/PtsVnf6
    and get me a fast URL so that I can upload to Telegram, without me slowing down for other users."""
