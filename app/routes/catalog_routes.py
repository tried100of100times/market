from flask import Blueprint
from app.handlers.catalog import catalog_handler, main_page_handler, part_detail_handler

catalog_bp = Blueprint("catalog", __name__)

# Императивная регистрация маршрутов
catalog_bp.add_url_rule("/", view_func=main_page_handler, methods=["GET"], endpoint="main_page")
catalog_bp.add_url_rule("/catalog", view_func=catalog_handler, methods=["GET"], endpoint="catalog_page")
catalog_bp.add_url_rule("/part/<path:part_num>", view_func=part_detail_handler, methods=["GET"], endpoint="part_detail")