from flask import abort, current_app, flash, redirect, render_template, url_for
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
 
from auth import auth_bp
from auth.forms import EmailForm, LoginForm, LogoutForm, ResetPasswordForm, SignupForm, StudentForm, DeleteStudentForm
from auth.models import Registration, Student
from auth.services import read_token, send_email, send_password_reset_email, send_verification_email
from extensions import db
 
 
 
 
@auth_bp.route("/signup", methods=["GET", "POST"])
def Signup():
    form = SignupForm()
    if form.validate_on_submit():
        username = form.username.data.strip().lower()
        email = form.email.data.strip().lower()
        existing = Registration.query.filter(
            or_(Registration.username == username, Registration.email == email)
        ).first()
        if existing:
            flash("That username or email is already registered.", "error")
        else:
            user = Registration(
                fullname=form.fullname.data.strip(), username=username, email=email
            )
            user.set_password(form.password.data)
            db.session.add(user)
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash("That username or email is already registered.", "error")
            else:
                try:
                    send_verification_email(user)
                    flash("Account created. Check your email to verify it.", "success")
                except Exception:
                    current_app.logger.exception("Could not send verification email.")
                    flash("Account created, but the verification email could not be sent. Use the resend link to try again.", "warning")
                return redirect(url_for("auth.Login"))
    return render_template("signup.html", form=form)
 
 
@auth_bp.route("/login", methods=["GET", "POST"])
def Login():
    if current_user.is_authenticated:
        return redirect(url_for("auth.Dashboard"))
    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data.strip().lower()
        user = Registration.query.filter_by(username=username).first()
        if user is None or not user.check_password(form.password.data):
            flash("Incorrect username or password.", "error")
        elif not user.email_verified:
            flash("Verify your email before logging in. You can request another verification email below.", "warning")
        else:
            login_user(user, remember=form.remember_me.data)
            return redirect(url_for("auth.Dashboard"))
    return render_template("login.html", form=form)
 
 
@auth_bp.route("/logout", methods=["POST"])
@login_required
def Logout():
    if not LogoutForm().validate_on_submit():
        abort(400)
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.Login"))
 
 
@auth_bp.route("/dashboard")
@login_required
def Dashboard():
    return render_template("dashboard.html", logout_form=LogoutForm())
 
 
@auth_bp.route("/verify-email/<token>")
def VerifyEmail(token):
    data = read_token(token, "verify-email", 24 * 60 * 60)
    if not data:
        flash("That verification link is invalid or has expired.", "error")
        return redirect(url_for("auth.ResendVerification"))
 
    user = db.session.get(Registration, data.get("user_id"))
    if user is None or user.email != data.get("email"):
        flash("That verification link is invalid or has expired.", "error")
    elif not user.email_verified:
        user.email_verified = True
        db.session.commit()
        flash("Email verified. You can now log in.", "success")
    else:
        flash("Your email is already verified. You can log in.", "success")
    return redirect(url_for("auth.Login"))
 
 
@auth_bp.route("/resend-verification", methods=["GET", "POST"])
def ResendVerification():
    form = EmailForm()
    if form.validate_on_submit():
        user = Registration.query.filter_by(email=form.email.data.strip().lower()).first()
        if user and not user.email_verified:
            try:
                send_verification_email(user)
            except Exception:
                current_app.logger.exception("Could not send verification email.")
        flash("If that address has an unverified account, a verification email has been sent.", "success")
        return redirect(url_for("auth.Login"))
    return render_template("email_form.html", form=form, title="Resend verification email", button="Send verification email")
 
 
@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def ForgotPassword():
    form = EmailForm()
    if form.validate_on_submit():
        user = Registration.query.filter_by(email=form.email.data.strip().lower()).first()
        if user:
            try:
                send_password_reset_email(user)
            except Exception:
                current_app.logger.exception("Could not send password reset email.")
        flash("If an account uses that email, a password reset link has been sent.", "success")
        return redirect(url_for("auth.Login"))
    return render_template("email_form.html", form=form, title="Forgot password", button="Send reset link")
 
 
@auth_bp.route("/reset-password/<token>", methods=["GET", "POST"])
def ResetPassword(token):
    data = read_token(token, "reset-password", 30 * 60)
    user = db.session.get(Registration, data.get("user_id")) if data else None
    if user is None or data.get("reset_token") != user.reset_token:
        flash("That password reset link is invalid or has expired.", "error")
        return redirect(url_for("auth.ForgotPassword"))
 
    form = ResetPasswordForm()
    if form.validate_on_submit():
        user.set_password(form.password.data)
        user.reset_token = None
        db.session.commit()
        flash("Password updated. You can now log in.", "success")
        return redirect(url_for("auth.Login"))
    return render_template("reset_password.html", form=form)
 
 
@auth_bp.route("/profile")
@login_required
def Profile():
    return redirect(url_for("auth.Dashboard"))


 
@auth_bp.route('/students')
def AllStudents():
    students = Student.query.all()
    
    return render_template('students.html', title="All Students", students=students)


@auth_bp.route('/student/<int:student_id>/update', methods=['GET', 'POST'])
def UpdateStudent(student_id):
    student = db.get_or_404(Student, student_id)
    form = StudentForm(obj=student)

    if form.validate_on_submit():
        form.populate_obj(student)
        db.session.commit()
        flash("Student record updated successfully.", "success")
        return redirect(url_for("auth.AllStudents"))

    return render_template("update_student.html", form=form, student=student)


@auth_bp.route('/student/<int:student_id>/delete', methods=['POST'])
def DeleteStudent(student_id):
    form = DeleteStudentForm()
    if not form.validate_on_submit():
        abort(400)

    student = db.get_or_404(Student, student_id)
    db.session.delete(student)
    db.session.commit()
    flash("Student record deleted successfully.", "success")
    return redirect(url_for("auth.AllStudents"))



@auth_bp.route('/create-student', methods=['GET', 'POST'])
def CreateStudent():
    form = StudentForm()
    if form.validate_on_submit():
        student = Student(
            name=form.name.data,
            age=form.age.data,
            phoneNumber=form.phoneNumber.data,
            email=form.email.data,
            matriculationNumber=form.matriculationNumber.data,
            address=form.address.data,
        )
        db.session.add(student)
        db.session.commit()

        try:
            send_email(
                "Student record created",
                f"Hello {student.name},\n\nYour student record has been created successfully.",
                student.email,
            )
            flash("Student record created and confirmation email sent.", "success")
        except Exception:
            current_app.logger.exception("Could not send the student confirmation email.")
            flash("Student record created, but the confirmation email could not be sent.", "warning")

        return redirect(url_for("auth.CreateStudent"))

    return render_template("create_student.html", form=form)
