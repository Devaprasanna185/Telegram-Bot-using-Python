"""
utils/helpers.py
Shared utilities: keyboards, quotes, jokes, formatting helpers.
"""

import random
from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

# ── Quotes ─────────────────────────────────────────────────
QUOTES = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("In the middle of every difficulty lies opportunity.", "Albert Einstein"),
    ("It does not matter how slowly you go as long as you do not stop.", "Confucius"),
    ("Life is what happens when you're busy making other plans.", "John Lennon"),
    ("The future belongs to those who believe in their dreams.", "Eleanor Roosevelt"),
    ("It is during our darkest moments that we must focus to see the light.", "Aristotle"),
    ("Success is not final, failure is not fatal. It is the courage to continue that counts.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("The only impossible journey is the one you never begin.", "Tony Robbins"),
    ("In three words: it goes on.", "Robert Frost"),
    ("You miss 100% of the shots you don't take.", "Wayne Gretzky"),
    ("Whether you think you can or you think you can't, you're right.", "Henry Ford"),
    ("The best time to plant a tree was 20 years ago. The second best is now.", "Chinese Proverb"),
    ("An unexamined life is not worth living.", "Socrates"),
    ("Spread love everywhere you go.", "Mother Teresa"),
]

# ── Local Jokes Fallback ────────────────────────────────────
JOKES = [
    ("Why don't scientists trust atoms?", "Because they make up everything! 😄"),
    ("I told my wife she was drawing her eyebrows too high.", "She looked surprised. 😂"),
    ("Why don't eggs tell jokes?", "They'd crack each other up! 🥚"),
    ("What do you call a fish without eyes?", "A fsh! 🐟"),
    ("Why did the scarecrow win an award?", "He was outstanding in his field! 🌾"),
    ("I'm reading a book about anti-gravity.", "It's impossible to put down! 📚"),
    ("Why did the math book look so sad?", "It had too many problems! 📖"),
    ("What do you call a fake noodle?", "An impasta! 🍝"),
    ("Why can't you give Elsa a balloon?", "She'll let it go! ❄️"),
    ("What do you call cheese that isn't yours?", "Nacho cheese! 🧀"),
]


def get_random_quote() -> tuple[str, str]:
    """Return a random (quote, author) tuple."""
    return random.choice(QUOTES)


def get_random_joke() -> tuple[str, str]:
    """Return a random (setup, punchline) tuple."""
    return random.choice(JOKES)


# ── Reply Keyboard (bottom buttons) ────────────────────────
def main_reply_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("🌤 Weather"),   KeyboardButton("🎲 Joke")],
        [KeyboardButton("💬 Quote"),     KeyboardButton("🧮 Calculator")],
        [KeyboardButton("📋 Menu"),      KeyboardButton("ℹ️ Help")],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, input_field_placeholder="Choose or type a command…")


# ── Inline Menu ─────────────────────────────────────────────
def main_inline_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🌤 Weather",  callback_data="m_weather"),
            InlineKeyboardButton("🎲 Joke",     callback_data="m_joke"),
        ],
        [
            InlineKeyboardButton("💬 Quote",    callback_data="m_quote"),
            InlineKeyboardButton("🧮 Calc",     callback_data="m_calc"),
        ],
        [
            InlineKeyboardButton("📊 Bot Info", callback_data="m_info"),
            InlineKeyboardButton("❌ Close",    callback_data="m_close"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def back_button(callback: str = "m_back") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back to Menu", callback_data=callback)]])


# ── Weather emoji helper ────────────────────────────────────
def weather_emoji(description: str) -> str:
    d = description.lower()
    if "clear" in d:        return "☀️"
    if "rain" in d:         return "🌧️"
    if "drizzle" in d:      return "🌦️"
    if "snow" in d:         return "❄️"
    if "storm" in d:        return "⛈️"
    if "fog" in d or "mist" in d: return "🌫️"
    if "cloud" in d:        return "☁️"
    return "🌤️"


# ── Format file size ────────────────────────────────────────
def fmt_size(size_bytes: int) -> str:
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 ** 2):.1f} MB"
