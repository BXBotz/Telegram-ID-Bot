# Creator : https://GitHub.com/BXBotz >< https://telegram.me/BX_Botz [@BXBotz]

import os
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import Config
 
Telegram = Client(
    "Telegram ID Bot",
    bot_token = Config.BOT_TOKEN,
    api_id = Config.API_ID,
    api_hash = Config.API_HASH
)

@Telegram.on_message(filters.private & filters.command(["start"]))
async def start(bot, update):
    text = START_TEXT.format(update.from_user.id)
    reply_markup = START_BUTTON
    await update.reply_text(
        text=text,
        disable_web_page_preview=True,
        reply_markup=reply_markup,
        quote=True
    )

@Telegram.on_message(filters.private & filters.forwarded)
async def forwarded(bot, update):
    lines = []
    if update.forward_from:
        lines.append(f"👤 Forwarded user ID : `{update.forward_from.id}`")
    if update.forward_from_chat:
        lines.append(f"📢 Forwarded chat ID : `{update.forward_from_chat.id}`")
    if not lines:
        lines.append("This user hides their account in forwards, so the ID is not available.")
    await update.reply_text("\n".join(lines), quote=True)

@Telegram.on_message(filters.group & filters.command(["id"]))
async def group_id(bot, update):
    lines = [f"💬 Chat ID : `{update.chat.id}`"]
    target = update.reply_to_message.from_user if update.reply_to_message else update.from_user
    if target:
        lines.append(f"🆔 User ID : `{target.id}`")
    await update.reply_text("\n".join(lines), quote=True)

# COMMANDS

START_TEXT = """🆔 Your Telegram ID : `{}`"""

# BUTTONS

START_BUTTON = InlineKeyboardMarkup(
             [[
             InlineKeyboardButton('♻️ Updates Channel ♻️', url=f"https://telegram.me/{Config.UPDATE_CHANNEL}")
             ]]
        ) if Config.UPDATE_CHANNEL else None

Telegram.run()
