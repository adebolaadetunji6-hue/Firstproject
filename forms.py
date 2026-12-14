# from flask_wtf import FlaskForm
# from wtforms import BooleanField, PasswordField, StringField, IntegerField, SubmitField
# from wtforms.validators import DataRequired, Email, EqualTo, Length 


# class LogoutForm(FlaskForm):
#     pass
 
 
# class SignupForm(FlaskForm):
#     fullname = StringField("Full name", validators=[DataRequired(), Length(max=100)])
#     username = StringField("Username", validators=[DataRequired(), Length(min=3, max=100)])
#     email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
#     password = PasswordField("Password", validators=[DataRequired(), Length(min=10)])
#     confirm_password = PasswordField(
#         "Confirm password",
#         validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
#     )
#     submit = SubmitField("Create account")
 
 
# class LoginForm(FlaskForm):
#     username = StringField("Username", validators=[DataRequired()])
#     password = PasswordField("Password", validators=[DataRequired()])
#     remember_me = BooleanField("Remember me")
#     submit = SubmitField("Log in")
 
 
# class EmailForm(FlaskForm):
#     email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
#     submit = SubmitField("Continue")
 
 
# class ResetPasswordForm(FlaskForm):
#     password = PasswordField("New password", validators=[DataRequired(), Length(min=10)])
#     confirm_password = PasswordField(
#         "Confirm new password",
#         validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
#     )
#     submit = SubmitField("Save new password")
   

# class StudentForm(FlaskForm):
#     name = StringField('Name', validators=[DataRequired()])
#     age = IntegerField('Age', validators=[DataRequired()])
#     phoneNumber = StringField('Phone Number', validators=[DataRequired()])
#     email = StringField('Email', validators=[DataRequired(), Email()])
#     matriculationNumber = StringField('Matriculation Number', validators=[DataRequired()])
#     address = StringField('Address', validators=[DataRequired()])
#     submit = SubmitField('Submit')


# # class RegistrationForm(FlaskForm):
# #    Fullname = StringField('Full Name', validators=[DataRequired()])
# #    workemail = StringField('Work Email', validators=[DataRequired()])
# #    password = StringField('password', validators=[DataRequired()])
# #    Confirmpassword = StringField('Comfirm password', validators=[DataRequired()])  
# #    submit = SubmitField('Submit')


# class WelcomebackForm(FlaskForm):
#    Emailaddress = StringField('Email address', validators=[DataRequired()])
#    password = StringField('Password', validators=[DataRequired()])
#    submit = SubmitField('Submit')


  
# class SchoolForm(FlaskForm):
#       name = StringField('Name', validators=[DataRequired()])
#       code = StringField('Code', validators=[DataRequired()])
#       unit = IntegerField('Unit', validators=[DataRequired()])
#       submit = SubmitField('Submit')

# class DeleteStudentForm(FlaskForm):
#     pass
