from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['DEBUG'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://linuss:6548@10.200.3.16:3306/PCdatabaseflask'
app.secret_key = 'secretkey4321'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    #setter fast id på hver kolonne med username password osv.
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username") 
        password = request.form.get("password")
        action = request.form.get("action")

        print(f"DEBUG -> Username: {username}, Password: {password}, Action: {action}")
        

        if action  == "register":
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                return redirect("/wrong")


            if not username.isalpha():
                return redirect("/wrong")
            #spesifisrer at username må være string
            new_user = User(username=username, password=password)
            print("REGISTER")
            db.session.add(new_user)
            db.session.commit()
            return redirect("/success")

        elif action == "login":
            user = User.query.filter_by(username=username).first()
            if user and user.password == password:
                print("LOGIN")
                session.clear()
                session["user_id"] = user.id
                return redirect ("/home")
            else:
                return redirect("/wrong")
    return render_template("page.html")


        


@app.route("/home", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        action = request.form.get("action")
        category = request.form.get("category")

        if action == "refresh":
            return redirect("/home")

        if category == "motherboard":
            return redirect("/motherboard")

        if action == "delete":
            if "user.id" not in session:
                return redirect("/")

            user_id = session["user_id"]
            user_to_delete = User.query.get_or_404(user_id)

            db.session.delete(user_to_delete)
            db.session.commit()
            session.clear()
            print("user deleted!!!!!!")
            return redirect("/")
        else:
            print("didnt work!")
            return redirect("/home")


    return render_template("home.html")

@app.route("/motherboard", methods=["GET", "POST"])
def motherboard():
    if request.method == "POST":
        action = request.form.get("action")
        category = request.form.get("category")

        if action == "refresh":
            return redirect("/home")

        if action == "Motherboard":
            return redirect("/motherboardinfo")

    return render_template("motherboard.html")

@app.route("/motherboardinfo", methods=["GET", "POST"])
def motherboardinfo():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "refresh:":
            return redirect("/home")

    return render_template ("motherboardinfo.html") 




@app.route("/wrong")
def wrong ():
    return render_template("wrong.html")

@app.route("/success")
def Success ():
    return render_template("Success.html")



with app.app_context():
    db.create_all()
    print("du har tilkobling nå")


if __name__ == "__main__":
    app.run(debug=True)
