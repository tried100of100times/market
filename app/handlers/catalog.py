from flask import render_template, request
from app import db

def main_page_handler():
    return render_template("main.html")

def catalog_handler():
    search_query = request.args.get("q", "").strip()
    
    try:
        page = int(request.args.get("page", 1))
        if page < 1:
            page = 1
    except ValueError:
        page = 1

    parts = db.search_parts(search_query, page=page, per_page=36)
    
    return render_template(
        "index.html", 
        parts=parts, 
        search_query=search_query, 
        current_page=page
    )

def part_detail_handler(part_num):
    part, images = db.get_part_by_num(part_num)
    if not part:
        return "Part not found", 404
    return render_template("part.html", part=part, images=images)