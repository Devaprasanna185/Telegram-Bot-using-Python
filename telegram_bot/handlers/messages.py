"""
handlers/messages.py
Handles non-command messages: plain text, photos, stickers, documents.
"""

import random
import logging
from datetime import datetime

from telegram import Update
from telegram.ext import ContextTypes

from utils.helpers import (
    get_random_joke, get_random_quote,
    main_reply_keyboard, fmt_size,
)
from handlers.commands import (
    joke_command, quote_command,
    weather_command, help_command,
)

logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════
#  Plain text messages (also handles keyboard buttons)
# ═══════════════════════════════════════════════════
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    user = update.effective_user

    logger.info(f"[MSG] {user.full_name}: {text[:60]}")

    # ── Keyboard button shortcuts ────────────────────────
    if text == "🌤 Weather":
        await update.message.reply_text(
            "🌍 Which city?\nType: `/weather <city>`\nExample: `/weather Mumbai`",
            parse_mode="Markdown",
        )
        return

    if text == "🎲 Joke":
        await joke_command(update, context)
        return

    if text == "💬 Quote":
        await quote_command(update, context)
        return

    if text == "🧮 Calculator":
        await update.message.reply_text(
            "🧮 Send me a math problem!\nExample: `/calc 12 * 8 + 4`",
            parse_mode="Markdown",
        )
        return

    if text == "📋 Menu":
        from utils.helpers import main_inline_menu
        await update.message.reply_text(
            "📱 *Choose an option:*",
            parse_mode="Markdown",
            reply_markup=main_inline_menu(),
        )
        return

    if text == "ℹ️ Help":
        await help_command(update, context)
        return

    # ── Greetings ────────────────────────────────────────
    greetings = ["hi", "hello", "hey", "hii", "helo", "sup", "yo", "howdy", "hiya"]
    if text.lower() in greetings or any(text.lower().startswith(g) for g in greetings):
        responses = [
            f"👋 Hey {user.first_name}! How can I help you today?",
            f"Hi {user.first_name}! 😊 Type /help to see what I can do!",
            f"Hello there, {user.first_name}! 🤖 Ready to assist!",
            f"Hey! 👋 Great to see you, {user.first_name}!",
        ]
        await update.message.reply_text(random.choice(responses))
        return

    # ── Thanks ───────────────────────────────────────────
    thanks = ["thanks", "thank you", "thx", "ty", "tysm", "thank u"]
    if text.lower() in thanks:
        responses = [
            "You're welcome! 😊",
            "Happy to help! 🙌",
            "Anytime! 🤖",
            "No problem at all! 😄",
        ]
        await update.message.reply_text(random.choice(responses))
        return

    # ── How are you ──────────────────────────────────────
    how_are = ["how are you", "how r u", "how are u", "hows it going", "how's it going"]
    if any(h in text.lower() for h in how_are):
        responses = [
            "I'm doing great, thanks for asking! 🤖💪",
            "Running perfectly! How about you? 😊",
            "All systems operational! 🚀",
        ]
        await update.message.reply_text(random.choice(responses))
        return

    # ── Smart keyword detection (no / needed) ────────────
    t = text.lower()

    # Joke keywords
    if any(w in t for w in ["joke", "jokes", "funny", "laugh", "make me laugh"]):
        await joke_command(update, context)
        return

    # Quote keywords
    if any(w in t for w in ["quote", "quotes", "inspire", "motivation", "motivate"]):
        await quote_command(update, context)
        return

    # Weather keywords
    if any(w in t for w in ["weather", "temperature", "climate", "forecast"]):
        words = text.split()
        city = None
        for i, w in enumerate(words):
            if w.lower() in ["weather", "temperature", "climate", "forecast"]:
                remaining = [x for x in words[i+1:] if x.lower() not in ["in", "of", "for", "at"]]
                if remaining:
                    city = " ".join(remaining)
                break
        if city:
            from handlers.commands import _fetch_and_send_weather
            await _fetch_and_send_weather(update, city)
        else:
            await update.message.reply_text(
                "🌍 Which city's weather do you want?\nExample: `weather Hyderabad`",
                parse_mode="Markdown",
            )
        return

    # Calculator keywords
    if any(w in t for w in ["calc", "calculate", "math", "solve"]):
        await update.message.reply_text(
            "🧮 Send me a math expression!\nExample: `/calc 25 * 4 + 10`",
            parse_mode="Markdown",
        )
        return

    # Movie / film questions
    if any(w in t for w in ["movie", "film", "actor", "actress", "director", "series", "show", "cinema"]):
        await update.message.reply_text(
            f"🎬 I'm not a movie database, but here's where you can search:\n\n"
            f"🔗 [IMDb](https://www.imdb.com/find?q={text.replace(' ', '+')})\n"
            f"🔗 [Google Search](https://www.google.com/search?q={text.replace(' ', '+')})\n\n"
            f"I can help with *weather, jokes, quotes, calculator & more!*\nType /help to see all commands.",
            parse_mode="Markdown",
            disable_web_page_preview=True,
        )
        return

    # News questions
    if any(w in t for w in ["news", "latest news", "breaking"]):
        await update.message.reply_text(
            "📰 For latest news, check:\n\n"
            "🔗 [Google News](https://news.google.com)\n"
            "🔗 [BBC News](https://bbc.com/news)\n\n"
            "I can help with *weather, jokes, quotes & more!* Type /help",
            parse_mode="Markdown",
            disable_web_page_preview=True,
        )
        return

    # Default — unknown message
    hints = [
        "💡 Try /joke for a laugh!",
        "💡 Try /weather Hyderabad for weather!",
        "💡 Try /quote for inspiration!",
        "💡 Try /calc 2 + 2 for quick math!",
        "💡 Type /help to see all commands!",
    ]
    await update.message.reply_text(
        f"🤖 I don't understand that yet!\n\n{random.choice(hints)}",
        parse_mode="Markdown",
    )


# ═══════════════════════════════════════════════════
#  Photo Handler
# ═══════════════════════════════════════════════════
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    caption = update.message.caption or ""
    photo = update.message.photo[-1]  # Largest available size
    file_size = fmt_size(photo.file_size or 0)

    responses = [
        "📸 *Nice photo!* Thanks for sharing!",
        "🖼 *Great picture!* Looks wonderful!",
        "📷 *Beautiful shot!* Love it!",
        "🌟 *Awesome image!* Really cool!",
    ]
    text = random.choice(responses)
    if caption:
        text += f"\n\n📝 Caption: _{caption}_"
    text += f"\n\n📦 Size: `{file_size}`"

    await update.message.reply_text(text, parse_mode="Markdown")
    logger.info(f"[PHOTO] from {update.effective_user.full_name}")


# ═══════════════════════════════════════════════════
#  Sticker Handler
# ═══════════════════════════════════════════════════
async def handle_sticker(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sticker = update.message.sticker
    emoji = sticker.emoji or "🎭"
    responses = [
        f"{emoji} Cool sticker!",
        f"😄 Love that sticker!",
        f"🎨 Nice one! {emoji}",
        f"😂 Haha! Great sticker {emoji}",
    ]
    await update.message.reply_text(random.choice(responses))


# ═══════════════════════════════════════════════════
#  Document / File Handler
# ═══════════════════════════════════════════════════
async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    doc = update.message.document
    name = doc.file_name or "Unknown file"
    size = fmt_size(doc.file_size or 0)
    mime = doc.mime_type or "unknown"

    # Determine file type emoji
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    icons = {
        "pdf": "📕", "doc": "📘", "docx": "📘",
        "xls": "📗", "xlsx": "📗", "csv": "📊",
        "zip": "🗜️", "rar": "🗜️", "tar": "🗜️",
        "mp3": "🎵", "mp4": "🎬", "mov": "🎬",
        "jpg": "🖼️", "jpeg": "🖼️", "png": "🖼️",
        "py": "🐍", "js": "💛", "html": "🌐",
        "txt": "📄",
    }
    icon = icons.get(ext, "📁")

    text = (
        f"{icon} *File Received!*\n\n"
        f"📄 *Name:* `{name}`\n"
        f"📦 *Size:* `{size}`\n"
        f"🔖 *Type:* `{mime}`\n"
        f"🆔 *File ID:* `{doc.file_id[:24]}...`"
    )
    await update.message.reply_text(text, parse_mode="Markdown")
    logger.info(f"[DOC] {name} ({size}) from {update.effective_user.full_name}")
