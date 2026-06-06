import aiosqlite
from config import DATABASE_PATH


async def init_db():
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                content_type TEXT NOT NULL,  -- text, link, document, image
                content TEXT NOT NULL,
                tag TEXT DEFAULT 'general',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_item(user_id: int, content_type: str, content: str, tag: str = "general"):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "INSERT INTO items (user_id, content_type, content, tag) VALUES (?, ?, ?, ?)",
            (user_id, content_type, content, tag)
        )
        await db.commit()


async def search_items(user_id: int, keyword: str):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT id, content_type, content, tag, created_at FROM items WHERE user_id = ? AND content LIKE ? ORDER BY created_at DESC LIMIT 10",
            (user_id, f"%{keyword}%")
        ) as cursor:
            return await cursor.fetchall()


async def get_recent_items(user_id: int, limit: int = 5):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT id, content_type, content, tag, created_at FROM items WHERE user_id = ? ORDER BY created_at DESC LIMIT ?",
            (user_id, limit)
        ) as cursor:
            return await cursor.fetchall()


async def delete_item(user_id: int, item_id: int):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "DELETE FROM items WHERE id = ? AND user_id = ?",
            (item_id, user_id)
        )
        await db.commit()
