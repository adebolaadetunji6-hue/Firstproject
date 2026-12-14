# from flask_login import LoginManager, login_required, login_user, logout_user
# from flask_mailman import EmailMessage, Mail
# from flask_migrate import Migrate
# from flask_sqlalchemy import SQLAlchemy


# db = SQLAlchemy()
# mail = Mail()
# login_manager = LoginManager()
# migrate = Migrate()


from flask_login import LoginManager
from flask_mailman import Mail
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
 
db = SQLAlchemy()
mail = Mail()
login_manager = LoginManager()
migrate = Migrate()