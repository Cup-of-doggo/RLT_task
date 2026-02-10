import os

from dotenv import load_dotenv

import json_db
import asyncpg
import asyncio

load_dotenv(override=True)

async def load():
    conn = await asyncpg.connect(os.getenv("DATABASE_DSN"))

    with open("videos.json_db", "r") as f:
        data = json_db.load(f)

    for video in data["videos"]:
        await conn.execute("""
            INSERT INTO videos VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)
            ON CONFLICT (id) DO NOTHING
        """,
            video["id"],
            video["creator_id"],
            video["video_created_at"],
            video["views_count"],
            video["likes_count"],
            video["comments_count"],
            video["reports_count"],
            video["created_at"],
            video["updated_at"],
        )

        for s in video["snapshots"]:
            await conn.execute("""
                INSERT INTO video_snapshots VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12)
                ON CONFLICT (id) DO NOTHING
            """,
                s["id"],
                video["id"],
                s["views_count"],
                s["likes_count"],
                s["comments_count"],
                s["reports_count"],
                s["delta_views_count"],
                s["delta_likes_count"],
                s["delta_comments_count"],
                s["delta_reports_count"],
                s["created_at"],
                s["updated_at"],
            )

    await conn.close()

asyncio.run(load())