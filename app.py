from flask import Flask, render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

app = Flask(__name__)
bcrypt = Bcrypt(app)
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

            hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            new_user = User(username=username, password=hashed_password)
            print("REGISTER")
            db.session.add(new_user)
            db.session.commit()
            return redirect("/success")

        elif action == "login":
            user = User.query.filter_by(username=username).first()
            if user and bcrypt.check_password_hash(user.password, password):
                print("LOGIN")
                session.clear()
                session["user_id"] = user.id
                return redirect ("/home")
            else:
                return redirect("/wrong")
    return render_template("page.html")


        
PRODUCTS = {
    "motherboard": [
        {"name": "ASUS ROG Strix X870E-E GAMING WIFI Hovedkort", "price": 6490},
        {"name": "Gigabyte B850 GAMING WF6 Hovedkort", "price": 2990},
        {"name": "ASUS X870 MAX GAMING WIFI7 Hovedkort", "price": 3490},
        {"name": "Asus TUF Gaming B850I WIFI NEO Hovedkort", "price": 3290},
        {"name": "Gigabyte B850 EAGLE WIFI6E Hovedkort", "price": 2490},
        {"name": "ASUS TUF GAMING B760-PLUS WIFI Hovedkort", "price": 2290},
        {"name": "Asus ROG Strix Z890-F Gaming WIFI Hovedkort", "price": 5190},
        {"name": "Gigabyte B650E AORUS STEALTH ICE Hovedkort", "price": 3190},
        {"name": "MSI MAG B650 TOMAHAWK WIFI Hovedkort", "price": 2490},
        {"name": "MSI MPG X870E CARBON WIFI Hovedkort", "price": 6290},
        {"name": "ASRock B650M Pro RS Hovedkort", "price": 1490},
        {"name": "ASRock X870 Taichi Hovedkort", "price": 6990},
        {"name": "Gigabyte Z790 AORUS ELITE AX Hovedkort", "price": 2790},
        {"name": "MSI PRO Z790-P WIFI Hovedkort", "price": 2190},
        {"name": "ASUS PRIME B650M-A WIFI II Hovedkort", "price": 1790},
    ],

    "CPU": [
        {"name": "AMD Ryzen 5 7500 Box", "price": 1990},
        {"name": "AMD Ryzen Threadripper 7970X Tray", "price": 26990},
        {"name": "AMD Ryzen 7 7700X3D CPU", "price": 3990},
        {"name": "Intel Core Ultra 7 270K Plus 3.7GHz prosessor", "price": 4690},
        {"name": "Intel Core Ultra 5 250KF Plus 4.2GHz prosessor", "price": 3190},
        {"name": "AMD Ryzen 7 9850X3D prosessor", "price": 5990},
        {"name": "AMD Ryzen Threadripper PRO 9955WX", "price": 19990},
        {"name": "Intel Core Ultra 9 285 CPU", "price": 6290},
        {"name": "AMD Ryzen 5 9600X prosessor", "price": 2490},
        {"name": "AMD Ryzen 7 9700X prosessor", "price": 3490},
        {"name": "AMD Ryzen 9 9950X3D prosessor", "price": 7490},
        {"name": "AMD Ryzen 5 5600 Box", "price": 1090},
        {"name": "Intel Core i5-14600K prosessor", "price": 2790},
        {"name": "Intel Core i7-14700K prosessor", "price": 3990},
        {"name": "Intel Core Ultra 7 265K prosessor", "price": 3790},
    ],

    "GPU": [
        {"name": "ASUS Dual GeForce RTX 3050 V2 OC", "price": 2190},
        {"name": "ASUS Prime Radeon RX 9070 GRE EVO OC Edition 12 GB", "price": 5490},
        {"name": "Gigabyte GeForce RTX 5090 WINDFORCE OC", "price": 31990},
        {"name": "Gigabyte Radeon RX 9070 GRE GAMING OC", "price": 5690},
        {"name": "Gainward GeForce RTX 5060 Ti Ghost", "price": 4690},
        {"name": "ASUS UGen Intel Arc Pro B70 32GB", "price": 7990},
        {"name": "Asrock Intel Arc B570 Challenger 10GB", "price": 1990},
        {"name": "PNY GeForce RTX 5060 Ti OC Dual Fan", "price": 4590},
        {"name": "MSI GeForce RTX 5070 Ti GAMING TRIO OC", "price": 11990},
        {"name": "ASUS TUF Gaming GeForce RTX 5080 OC", "price": 17990},
        {"name": "Zotac GeForce RTX 5070 Twin Edge OC", "price": 6490},
        {"name": "Sapphire Pulse Radeon RX 9070 XT 16GB", "price": 7490},
        {"name": "PowerColor Hellhound Radeon RX 9060 XT 16GB", "price": 4690},
        {"name": "Gigabyte GeForce RTX 5060 WINDFORCE OC 8GB", "price": 3490},
        {"name": "MSI GeForce RTX 4060 VENTUS 2X BLACK OC", "price": 2990},
    ],

    "PSU": [
        {"name": "Phanteks AMP GH 650W PSU", "price": 890},
        {"name": "Corsair RM850e 850W 80+ Gold PSU", "price": 1390},
        {"name": "be quiet! Straight Power 12 1000W PSU", "price": 2290},
        {"name": "Seasonic FOCUS GX-750 750W PSU", "price": 1490},
        {"name": "MSI MAG A750GL PCIE5 750W PSU", "price": 990},
        {"name": "ASUS ROG Thor 1200W Platinum II PSU", "price": 3990},
        {"name": "Cooler Master MWE Gold 850 V2 PSU", "price": 1090},
        {"name": "Gigabyte UD850GM PG5 850W PSU", "price": 1090},
        {"name": "Corsair RM1000x 1000W 80+ Gold PSU", "price": 2090},
        {"name": "Seasonic PRIME TX-1000 1000W PSU", "price": 3490},
        {"name": "be quiet! Pure Power 12 M 750W PSU", "price": 1190},
        {"name": "NZXT C850 850W 80+ Gold PSU", "price": 1490},
        {"name": "Thermaltake Toughpower GF3 1200W PSU", "price": 2290},
        {"name": "EVGA SuperNOVA 850 G6 850W PSU", "price": 1590},
        {"name": "Fractal Design Ion+ 2 Platinum 760W PSU", "price": 1790},
    ],

    "SSD": [
        {"name": "Samsung 990 PRO 2TB NVMe SSD", "price": 2790},
        {"name": "WD Black SN850X 1TB NVMe SSD", "price": 1490},
        {"name": "Crucial T500 2TB NVMe SSD", "price": 2390},
        {"name": "Kingston NV3 1TB NVMe SSD", "price": 890},
        {"name": "Corsair MP700 PRO 2TB PCIe 5.0 SSD", "price": 3490},
        {"name": "Seagate FireCuda 530 1TB NVMe SSD", "price": 1790},
        {"name": "Lexar NM790 2TB NVMe SSD", "price": 1890},
        {"name": "Solidigm P44 Pro 1TB NVMe SSD", "price": 1390},
        {"name": "Samsung 980 PRO 1TB NVMe SSD", "price": 1590},
        {"name": "WD Black SN770 500GB NVMe SSD", "price": 690},
        {"name": "Crucial P3 Plus 2TB NVMe SSD", "price": 1590},
        {"name": "Kingston KC3000 2TB NVMe SSD", "price": 2290},
        {"name": "Samsung 870 EVO 1TB SATA SSD", "price": 1290},
        {"name": "Crucial MX500 500GB SATA SSD", "price": 790},
        {"name": "SanDisk Ultra 3D 1TB SATA SSD", "price": 1090},
    ],

    "HARDDRIVE": [
        {"name": "Seagate BarraCuda 2TB Harddisk", "price": 790},
        {"name": "WD Blue 4TB Harddisk", "price": 1290},
        {"name": "Toshiba P300 3TB Harddisk", "price": 990},
        {"name": "Seagate IronWolf 8TB Harddisk", "price": 2490},
        {"name": "WD Red Plus 6TB Harddisk", "price": 1890},
        {"name": "Seagate Exos X18 16TB Harddisk", "price": 4290},
        {"name": "Toshiba N300 10TB Harddisk", "price": 2990},
        {"name": "WD Gold 12TB Harddisk", "price": 3690},
        {"name": "Seagate BarraCuda 1TB Harddisk", "price": 590},
        {"name": "WD Blue 2TB Harddisk", "price": 790},
        {"name": "Toshiba X300 6TB Harddisk", "price": 1790},
        {"name": "Seagate IronWolf Pro 12TB Harddisk", "price": 3590},
        {"name": "WD Red Pro 8TB Harddisk", "price": 2690},
        {"name": "Seagate Exos X20 20TB Harddisk", "price": 4990},
        {"name": "WD Purple 4TB Harddisk", "price": 1290},
    ],

    "RAM": [
        {"name": "Corsair Vengeance 32GB DDR5-6000 RAM", "price": 1990},
        {"name": "G.Skill Trident Z5 RGB 32GB DDR5-6400 RAM", "price": 2390},
        {"name": "Kingston FURY Beast 16GB DDR5-5600 RAM", "price": 990},
        {"name": "Crucial Pro 64GB DDR5-5600 RAM", "price": 3790},
        {"name": "TeamGroup T-Force Delta RGB 32GB DDR5-6000 RAM", "price": 1890},
        {"name": "Patriot Viper Venom 16GB DDR5-6000 RAM", "price": 1090},
        {"name": "Corsair Dominator Titanium 64GB DDR5-6600 RAM", "price": 5490},
        {"name": "ADATA XPG Lancer 32GB DDR5-6000 RAM", "price": 1790},
        {"name": "G.Skill Ripjaws S5 32GB DDR5-5600 RAM", "price": 1690},
        {"name": "Kingston FURY Renegade 32GB DDR5-6400 RAM", "price": 2190},
        {"name": "Corsair Vengeance RGB 64GB DDR5-6000 RAM", "price": 3990},
        {"name": "Crucial 16GB DDR4-3200 RAM", "price": 590},
        {"name": "G.Skill Ripjaws V 32GB DDR4-3600 RAM", "price": 1190},
        {"name": "Corsair Vengeance LPX 16GB DDR4-3200 RAM", "price": 690},
        {"name": "TeamGroup T-Create Expert 32GB DDR5-6000 RAM", "price": 1790},
    ],

    "CASE": [
        {"name": "Fractal Design North Kabinett", "price": 1990},
        {"name": "NZXT H5 Flow Kabinett", "price": 1190},
        {"name": "Lian Li O11 Dynamic EVO Kabinett", "price": 1790},
        {"name": "Corsair 4000D Airflow Kabinett", "price": 990},
        {"name": "Phanteks Eclipse G360A Kabinett", "price": 990},
        {"name": "be quiet! Pure Base 500DX Kabinett", "price": 1190},
        {"name": "Cooler Master MasterBox TD500 Mesh Kabinett", "price": 1190},
        {"name": "Montech AIR 903 MAX Kabinett", "price": 890},
        {"name": "Fractal Design Meshify 2 Kabinett", "price": 1890},
        {"name": "Lian Li Lancool 216 Kabinett", "price": 1290},
        {"name": "NZXT H9 Flow Kabinett", "price": 1790},
        {"name": "Corsair 5000D Airflow Kabinett", "price": 1790},
        {"name": "Phanteks NV5 Kabinett", "price": 1190},
        {"name": "be quiet! Silent Base 802 Kabinett", "price": 1990},
        {"name": "Antec C8 Kabinett", "price": 1590},
    ],

    "CPUCOOLER": [
        {"name": "Noctua NH-D15 CPU-kjøler", "price": 1490},
        {"name": "be quiet! Dark Rock Pro 5 CPU-kjøler", "price": 1290},
        {"name": "Arctic Liquid Freezer III 360 CPU-kjøler", "price": 1390},
        {"name": "Corsair iCUE H150i Elite 360mm CPU-kjøler", "price": 2290},
        {"name": "DeepCool AK620 CPU-kjøler", "price": 690},
        {"name": "Thermalright Peerless Assassin 120 SE CPU-kjøler", "price": 350},
        {"name": "NZXT Kraken Elite 280 CPU-kjøler", "price": 2990},
        {"name": "Cooler Master Hyper 212 Black Edition CPU-kjøler", "price": 450},
        {"name": "Noctua NH-U12S CPU-kjøler", "price": 990},
        {"name": "Noctua NH-L9i CPU-kjøler", "price": 690},
        {"name": "DeepCool LS720 CPU-kjøler", "price": 1690},
        {"name": "Arctic Freezer 36 CPU-kjøler", "price": 400},
        {"name": "Corsair iCUE H100i Elite 240mm CPU-kjøler", "price": 1790},
        {"name": "Thermalright Phantom Spirit 120 SE CPU-kjøler", "price": 450},
        {"name": "be quiet! Pure Rock 2 CPU-kjøler", "price": 450},
    ],
}

@app.route("/home", methods=["GET", "POST"])
def home():
        selected = None

        if request.method == "POST":
            action = request.form.get("action")
            category = request.form.get("category")
            buy = request.form.get("buy")

            if buy:
                name, price = buy.split("|")
                item = handlekurv(db_event_name=name, db_event_price=price)
                db.session.add(item)
                db.session.commit()
                print("Item added to handlekurv")
                return redirect("/home")

            if category in PRODUCTS:
                selected = category

            if action == "shoppingcart":
                return redirect("/handlekurv")

            if action == "refresh":
                return redirect("/home")

            elif action == "delete":
                if "user_id" not in session:
                    return redirect("/home")

                user_id = session["user_id"]
                User_to_delete = User.query.get_or_404(user_id)

                db.session.delete(User_to_delete)
                db.session.commit()
                session.clear()
                print("user deleted!!!!!!")
                return redirect("/")

        items = handlekurv.query.all()
        total = sum(int(i.db_event_price) for i in items if i.db_event_price)
        return render_template("home.html", PRODUCTS=PRODUCTS, selected=selected, items=items, total=total)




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

        if action == "refresh":
            return redirect("/home")

        if action == "shoppingcart":
            return redirect("/handlekurv")

        if action == "reset":
            handlekurv.query.delete()
            db.session.commit()

            print("handlekurv reset!")
            return redirect("/handlekurv")
            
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
