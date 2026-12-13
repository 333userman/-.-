import aiosqlite
from config import DB_PATH

async def init():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS apps (
            track_id TEXT, country TEXT,
            name TEXT, url TEXT, icon TEXT, version TEXT,
            added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (track_id, country)
        )""")
        await db.commit()

async def upsert(app: dict):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
        INSERT OR REPLACE INTO apps (track_id,country,name,url,icon,version)
        VALUES (?,?,?,?,?,?)""",
        (app["track_id"],app["country"],app["name"],app["url"],app["icon"],app["version"]))
        await db.commit()

async def all_apps():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT track_id,country,name,url,icon,version,added_at FROM apps ORDER BY added_at DESC")
        rows = await cur.fetchall()
        return [dict(zip(["track_id","country","name","url","icon","version","added_at"],r)) for r in rows]