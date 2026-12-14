from flask import Blueprint, render_template

main_bp = Blueprint(
    "main",
    __name__,
    template_folder="main/templates",
    static_folder="main/static",
    static_url_path="/main-static",
)


@main_bp.route("/")
def Homepage():
    return render_template("homepage/index.html", title="Owna | Your store, online")
