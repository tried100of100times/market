from flask import jsonify, redirect, render_template, request, url_for
from app import db

def board_page_handler():
    posts = db.get_board_posts()
    return render_template("board.html", posts=posts)

def new_post_handler():
    author = request.form.get("author", "").strip()
    content = request.form.get("content", "").strip()
    db.create_board_post(author, content)
    return redirect(url_for("board.board_page"))

def api_posts_handler():
    rows = db.get_board_posts()
    
    posts = [
        {"id": r[0], "author": r[1], "content": r[2], "created_at": r[3]}
        for r in rows
    ]
    return jsonify(posts)