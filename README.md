# VekVault 🗄️

Your personal second brain — right inside Telegram.

Forward anything to VekVault and it stores, organizes, and lets you search it all later.

## What it does

- Save text notes, links, documents, and images
- Tag items with `#tagname` for organization
- Search your vault by keyword
- View recent saves
- Delete items by ID

## Tech Stack

- Python 3.10+
- python-telegram-bot v20
- SQLite (via aiosqlite)

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/yourusername/vekvault.git
   cd vekvault
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file
   ```
   BOT_TOKEN=your_telegram_bot_token_here
   ```

4. Run the bot
   ```bash
   python main.py
   ```

## Usage

| Command | Description |
|---|---|
| `/start` | Welcome message + instructions |
| `/recent` | See your last 5 saved items |
| `/search <keyword>` | Search your vault |
| `/delete <id>` | Delete an item by ID |

**Tagging:** Start any message with `#tagname` to tag it. Example: `#work meeting notes for Monday`

## Roadmap

- [ ] Phase 1: Core bot (current)
- [ ] Phase 2: Web dashboard
- [ ] Phase 3: AI summarization + smart tagging
