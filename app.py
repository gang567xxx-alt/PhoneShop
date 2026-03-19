from flask import Flask, render_template, request, redirect, url_for
from models import db, User, Phone
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 🔥 Upload config
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# 🔥 Secret
app.config['SECRET_KEY'] = 'secret123'

# 🔥 รองรับ Render DB
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DATABASE_URL") or "sqlite:///data.db"

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@app.route("/")
def home():
    phones = Phone.query.all()
    return render_template("phones.html", phones=phones)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User(username=username, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username, password=password).first()

        if user:
            login_user(user)
            return redirect(url_for("dashboard"))

    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    phones = Phone.query.all()
    return render_template("dashboard.html", phones=phones)

@app.route("/add_phone", methods=["POST"])
def add_phone():
    name = request.form["name"]
    brand = request.form["brand"]
    price = request.form["price"]

    ram = request.form["ram"]
    storage = request.form["storage"]
    cpu = request.form["cpu"]
    battery = request.form["battery"]

    file = request.files["image"]

    filename = ""

    if file and file.filename != "":
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    phone = Phone(
        name=name,
        brand=brand,
        price=price,
        image="uploads/" + filename,
        ram=ram,
        storage=storage,
        cpu=cpu,
        battery=battery
    )

    db.session.add(phone)
    db.session.commit()

    return redirect(url_for("dashboard"))

@app.route("/delete_phone/<int:id>")
def delete_phone(id):
    phone = Phone.query.get(id)

    db.session.delete(phone)
    db.session.commit()

    return redirect(url_for("dashboard"))

@app.route("/search")
def search():
    keyword = request.args.get("q")

    phones = Phone.query.filter(Phone.name.contains(keyword)).all()

    return render_template("phones.html", phones=phones)

# 🔥 สำคัญสำหรับ Render
with app.app_context():
    db.create_all()