import psycopg2
from app.config import DB_CONFIG

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

def search_parts(search_query: str, page: int = 1, per_page: int = 36):
    conn = get_db_connection()
    cur = conn.cursor()
    
    search_query = search_query.strip() if search_query else ""
    offset = (page - 1) * per_page
    
    if search_query:
        cur.execute(
            """
            SELECT DISTINCT 
                p.part_num,
                m.ext_id AS bricklink_id,
                ip.img_url,
                p.name,
                CASE WHEN m.ext_id ILIKE %s THEN 0 ELSE 1 END AS relevance
            FROM parts p
            LEFT JOIN part_ext_mapping m ON p.part_num = m.part_num AND m.ext_system = 'BL'
            LEFT JOIN inventory_parts ip ON p.part_num = ip.part_num
            WHERE (m.ext_id ILIKE %s OR p.part_num ILIKE %s OR p.name ILIKE %s)
            ORDER BY relevance ASC, p.part_num
            LIMIT %s OFFSET %s;
            """,
            (search_query, f"%{search_query}%", f"%{search_query}%", f"%{search_query}%", per_page, offset),
        )
    else:
        cur.execute(
            """
            SELECT DISTINCT 
                p.part_num,
                m.ext_id AS bricklink_id,
                ip.img_url,
                p.name
            FROM parts p
            JOIN part_ext_mapping m ON p.part_num = m.part_num AND m.ext_system = 'BL'
            JOIN inventory_parts ip ON p.part_num = ip.part_num
            WHERE ip.img_url IS NOT NULL AND ip.img_url != ''
            ORDER BY p.part_num ASC
            LIMIT %s OFFSET %s;
            """,
            (per_page, offset)
        )

    parts = cur.fetchall()
    cur.close()
    conn.close()
    return parts

def get_part_by_num(part_num: str):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT 
            p.part_num,
            p.name,
            COALESCE(m.ext_id, '') AS bricklink_id
        FROM parts p
        LEFT JOIN part_ext_mapping m ON p.part_num = m.part_num AND m.ext_system = 'BL'
        WHERE p.part_num = %s OR m.ext_id = %s;
        """,
        (part_num, part_num),
    )
    part = cur.fetchone()

    if not part:
        cur.close()
        conn.close()
        return None, []

    real_part_num = part[0]

    cur.execute(
        """
        SELECT DISTINCT img_url 
        FROM inventory_parts 
        WHERE part_num = %s AND img_url IS NOT NULL AND img_url != '';
        """,
        (real_part_num,),
    )
    images = [row[0] for row in cur.fetchall()]

    cur.close()
    conn.close()
    return part, images

def get_board_posts(after_id: int = 0, limit: int = 50):
    conn = get_db_connection()
    cur = conn.cursor()

    if after_id > 0:
        cur.execute(
            """
            SELECT id, author, content, 
                   TO_CHAR(created_at, 'YYYY-MM-DD HH24:MI:SS') as created_at 
            FROM board_posts 
            WHERE id > %s 
            ORDER BY id ASC;
            """,
            (after_id,),
        )
    else:
        cur.execute(
            """
            SELECT id, author, content, 
                   TO_CHAR(created_at, 'YYYY-MM-DD HH24:MI:SS') as created_at 
            FROM board_posts 
            ORDER BY id DESC 
            LIMIT %s;
            """,
            (limit,),
        )

    posts = cur.fetchall()
    cur.close()
    conn.close()
    return posts

def create_board_post(author: str, content: str):
    if not content:
        return
    if not author:
        author = "Аноним"

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO board_posts (author, content) VALUES (%s, %s)",
        (author, content),
    )
    conn.commit()
    cur.close()
    conn.close()