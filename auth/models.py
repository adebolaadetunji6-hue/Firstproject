from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash
 
from extensions import db
 
class Registration(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    email_verified = db.Column(db.Boolean, default=False, nullable=False)
    reset_token = db.Column(db.String(64), nullable=True)
 
    @property
    def is_active(self):
        return self.email_verified
 
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
 
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    


 
 
# class Student(db.Model):
#     __tablename__ = "students"
 
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100))
#     age = db.Column(db.Integer)
#     phoneNumber = db.Column(db.Integer)
#     email = db.Column(db.String)
#     matriculationNumber = db.Column(db.String)
#     address = db.Column(db.String)

#     @property
#     def is_active(self):
#         return self.email_verified
     
#     def set_password(self, password):
#         self.password_hash = generate_password_hash(password)
     
#     def check_password(self, password):
#         return check_password_hash(self.password_hash, password)



# class School(db.Model):
#         __tablename__ = "school"

#         id = db.Column(db.Integer, primary_key=True)
#         name = db.Column(db.String(100))
#         code = db.Column(db.String)
#         unit = db.Column(db.Integer)


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    phoneNumber = db.Column(db.String(32))
    email = db.Column(db.String(255))
    matriculationNumber = db.Column(db.String(100))
    address = db.Column(db.String(255))