import sqlite3


def init_db():
    conn = sqlite3.connect('stats.db')
    cursor = conn.cursor()

    # Итоговая статистика
    cursor.execute('''CREATE TABLE IF NOT EXISTS videos (
        id BIGINT PRIMARY KEY,
        creator_id BIGINT NOT NULL,
        video_created_at TIMESTAMP NOT NULL,
        views_count BIGINT,
        likes_count BIGINT,
        comments_count BIGINT,
        reports_count BIGINT,
        created_at TIMESTAMP,
        updated_at TIMESTAMP
    )''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS snapshots (
    id BIGINT PRIMARY KEY,
    video_id BIGINT REFERENCES videos(id),
    views_count BIGINT,
    likes_count BIGINT,
    comments_count BIGINT,
    reports_count BIGINT,
    delta_views_count BIGINT,
    delta_likes_count BIGINT,
    delta_comments_count BIGINT,
    delta_reports_count BIGINT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE INDEX idx_snapshots_created_at ON video_snapshots(created_at);
CREATE INDEX idx_snapshots_video_id ON video_snapshots(video_id);
    )''')

    conn.commit()
    conn.close()