# 🤖 Ultimate Telegram Bot — Python

A full-featured Telegram Bot built from scratch with Python.

---

## 📁 Project Structure

```
telegram_bot/
├── bot.py                 ← Entry point — run this!
├── requirements.txt       ← Python dependencies
├── .env.example           ← Copy to .env and fill in your token
│
├── handlers/
│   ├── commands.py        ← All /command handlers
│   ├── messages.py        ← Text / photo / sticker / file handlers
│   └── callbacks.py       ← Inline keyboard button handlers
│
└── utils/
    └── helpers.py         ← Keyboards, quotes, jokes, utilities
```

---

## ⚡ Quick Start

### Step 1 — Get your Bot Token
1. Open Telegram and search for **@BotFather**
2. Send `/newbot`
3. Follow the steps → you'll receive a token like:
   ```
   123456789:ABCdefGHIjklMNOpqrsTUVwxyz
   ```

### Step 2 — Setup the Project
```bash
# Clone / download this project, then:
cd telegram_bot

# Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3 — Configure your token
```bash
# Copy the example env file
cp .env.example .env

# Open .env and add your token:
BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

### Step 4 — Run!
```bash
python bot.py
```

You should see:
```
═══════════════════════════════════════════════════════
   🤖  ULTIMATE TELEGRAM BOT  — Starting...
═══════════════════════════════════════════════════════
✅  Handlers registered
🚀  Bot is LIVE! Press Ctrl+C to stop.
```

---

## 🔧 Commands

| Command | Description | Example |
|---------|-------------|---------|
| `/start` | Welcome message + keyboard | `/start` |
| `/help` | All commands list | `/help` |
| `/weather <city>` | Live weather | `/weather Hyderabad` |
| `/joke` | Random joke | `/joke` |
| `/quote` | Inspirational quote | `/quote` |
| `/calc <expr>` | Math calculator | `/calc 25 * 4 + 10` |
| `/poll <question>` | Create a poll | `/poll Do you like Python?` |
| `/remind <secs> <text>` | Set a reminder | `/remind 60 Drink water!` |
| `/id` | Your Telegram info | `/id` |
| `/menu` | Inline button menu | `/menu` |
| `/about` | Bot info | `/about` |

---

## 🌤 Optional: Live Weather

1. Sign up free at https://openweathermap.org/api
2. Get your free API key
3. Add to `.env`:
   ```
   WEATHER_API_KEY=your_key_here
   ```

Without the key, weather still works with demo data.

---

## 🚀 Deploy (Run 24/7)

### Option A — Railway (Free, easiest)
1. Push code to GitHub
2. Go to https://railway.app → New Project → Deploy from GitHub
3. Add `BOT_TOKEN` in environment variables
4. Done!

### Option B — Linux VPS
```bash
pip install -r requirements.txt
nohup python bot.py &    # Runs in background
```

### Option C — Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "bot.py"]
```

---

## 🛡️ Security

- **Never** commit your `.env` file to git
- Add `.env` to your `.gitignore`
- Rotate your token immediately if exposed (use `/revoke` in BotFather)

---

Built with ❤️ using Python + python-telegram-bot
