from flask import Flask
from app.routes.catalog_routes import catalog_bp
from app.routes.board_routes import board_bp

app = Flask(__name__)

# Регистрируем блюпринты в приложении
app.register_blueprint(catalog_bp)
app.register_blueprint(board_bp)