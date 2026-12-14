from dotenv import load_dotenv
from flask import Flask, render_template
 
load_dotenv()
 
from config import Config
from extensions import db, login_manager, mail, migrate
 
 
def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
 
    if not app.config.get("SECRET_KEY"):
        raise RuntimeError("Set SECRET_KEY in your .env file before starting the app.")
    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        raise RuntimeError("Set SQLALCHEMY_DATABASE_URI in your .env file before starting the app.")
 
    db.init_app(app)
    mail.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.Login"
    login_manager.login_message = "Please log in to view that page."
    migrate.init_app(app, db)
 
    # Import models before migrations inspect SQLAlchemy metadata.
    from auth.models import Registration
 
    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(Registration, int(user_id))
        except (TypeError, ValueError):
            return None
 
    from auth import auth_bp
    from main import main_bp
    import auth.routes
 
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
 
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404
 
    @app.errorhandler(500)
    def internal_server_error(error):
        return render_template("500.html"), 500
 
    return app
 
 
 
app = create_app()
 
 
if __name__ == "__main__":
    app.run(debug=True)
 
 