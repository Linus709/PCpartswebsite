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

class handlekurv(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    db_event_name = db.Column(db.String(100))
    db_event_price = db.Column(db.String(100))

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

        if category == "motherboard":
            return redirect("/motherboard")

        if action == "Motherboard":
            return redirect("/motherboardinfo")

        if action == "shoppingcart":
            return redirect("/handlekurv")

        if action == "refresh":
            return redirect("/home")

        elif action == "delete":
            if "user_id" not in session:
                return redirect("/motherboard")

            user_id = session["user_id"]
            User_to_delete = User.query.get_or_404(user_id)

            db.session.delete(User_to_delete)
            db.session.commit()
            session.clear()
            print("user deleted!!!!!!")
            return redirect("/")


    return render_template("home.html")

@app.route("/motherboard", methods=["GET", "POST"])
def motherboard():
    if request.method == "POST":
        action = request.form.get("action")
        category = request.form.get("category")
        buy = request.form.get("buy")

        if action == "refresh":
            return redirect("/home")

        if action == "Motherboard":
            return redirect("/motherboardinfo")

        if buy:
            name, price = buy.split("|")
            item = handlekurv(db_event_name=name, db_event_price=price)
            db.session.add(item)
            db.session.commit()
            print("IT WORKED")
            return redirect("/handlekurv")

    return render_template("motherboard.html")

@app.route("/motherboardinfo", methods=["GET", "POST"])
def motherboardinfo():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "refresh:":
            return redirect("/home")

        if action == "shoppingcart":
            return redirect("/handlekurv")

    return render_template ("motherboardinfo.html") 

@app.route("/handlekurv", methods=["GET", "POST"])
def shoppingcart():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "refresh:":
            return redirect("/home")

        if action == "shoppingcart":
            return redirect("/handlekurv")

        if action == "reset":
            if "user_id" not in session:
                return redirect("/motherboard")
            
            user_id = session["user_id"]
            User_to_reset = handlekurv.query.get_or_404(handlekurv)
            

    items = handlekurv.query.all()
    total = sum(int(i.db_event_price) for i in items if i.db_event_price)
    return render_template("handlekurv.html", items=items, total=total)

        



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
