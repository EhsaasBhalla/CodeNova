import os
import logging
from flask import Flask, request
from flask_login import current_user
from werkzeug.middleware.proxy_fix import ProxyFix
from flask_login import LoginManager
from models import db
from routes import auth_bp, admin_bp, chatbot_bp, user_bp
from flask_babel import Babel, _
from datetime import datetime

logging.basicConfig(level=logging.DEBUG)

def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get("SESSION_SECRET", "default-secret-key-for-development")
    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///chatbot.db")
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "pool_recycle": 300,
        "pool_pre_ping": True,
    }
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    babel = Babel()
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    def get_locale():
        return request.accept_languages.best_match(['en', 'es', 'fr', 'de', 'zh'])

    babel.init_app(app, locale_selector=get_locale)

    app.jinja_env.globals['now'] = datetime.now

    @login_manager.user_loader
    def load_user(user_id):
        from models.db import User
        return User.query.get(int(user_id))

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(chatbot_bp)
    app.register_blueprint(user_bp)

    @app.template_filter('to_datetime')
    def to_datetime_filter(value, format='%Y-%m-%d %H:%M:%S'):
        try:
            if isinstance(value, (int, float)):
                return datetime.fromtimestamp(value).strftime(format)
            elif isinstance(value, str):
                return datetime.strptime(value, format)
            return value
        except Exception as e:
            logging.error(f"Error in to_datetime filter: {str(e)}")
            return value

    @app.template_filter('strftime')
    def strftime_filter(value, format='%Y-%m-%d %H:%M:%S'):
        try:
            if isinstance(value, datetime):
                return value.strftime(format)
            return value
        except Exception as e:
            logging.error(f"Error in strftime filter: {str(e)}")
            return value

    @app.route('/')
    def index():
        from flask import render_template
        return render_template('landing.html')

    @app.errorhandler(404)
    def page_not_found(e):
        from flask import render_template
        return render_template('errors/404.html', bot_name="CodeNova"), 404

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
