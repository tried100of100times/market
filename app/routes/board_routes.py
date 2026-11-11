from flask import Blueprint
from app.handlers.board import api_posts_handler, board_page_handler, new_post_handler

board_bp = Blueprint("board", __name__)

# Императивная регистрация маршрутов
board_bp.add_url_rule("/board", view_func=board_page_handler, methods=["GET"], endpoint="board_page")
board_bp.add_url_rule("/board/new", view_func=new_post_handler, methods=["POST"], endpoint="new_post")
board_bp.add_url_rule("/api/board/posts", view_func=api_posts_handler, methods=["GET"], endpoint="api_posts")