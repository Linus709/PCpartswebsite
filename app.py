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
    {
        "name": "ASUS ROG Strix X870E-E GAMING WIFI Hovedkort",
        "price": 6490,
        "item": 1,
        "brand": "ASUS",
        "description": "Premium gaming motherboard with advanced connectivity, strong power delivery and extensive expansion options.",
        "socket": "AM5",
        "chipset": "AMD X870E",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "rog_strix_x870e-e_gaming_wifi_main.webp"
    },
    {
        "name": "Gigabyte B850 GAMING WF6 Hovedkort",
        "price": 2990,
        "item": 2,
        "brand": "Gigabyte",
        "description": "Modern gaming motherboard designed for AMD Ryzen processors with DDR5 memory and wireless connectivity.",
        "socket": "AM5",
        "chipset": "AMD B850",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard2.jpg"
    },
    {
        "name": "ASUS X870 MAX GAMING WIFI7 Hovedkort",
        "price": 3490,
        "item": 3,
        "brand": "ASUS",
        "description": "Gaming motherboard featuring the AMD X870 platform, DDR5 memory and modern WiFi connectivity.",
        "socket": "AM5",
        "chipset": "AMD X870",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard3.jpg"
    },
    {
        "name": "Asus TUF Gaming B850I WIFI NEO Hovedkort",
        "price": 3290,
        "item": 4,
        "brand": "ASUS",
        "description": "Compact gaming motherboard designed for small PC builds with modern AMD Ryzen support.",
        "socket": "AM5",
        "chipset": "AMD B850",
        "memory": "DDR5",
        "form_factor": "Mini-ITX",
        "image": "motherboard4.jpg"
    },
    {
        "name": "Gigabyte B850 EAGLE WIFI6E Hovedkort",
        "price": 2490,
        "item": 5,
        "brand": "Gigabyte",
        "description": "Versatile motherboard for AMD Ryzen systems with DDR5 memory and WiFi 6E connectivity.",
        "socket": "AM5",
        "chipset": "AMD B850",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard5.jpg"
    },
    {
        "name": "ASUS TUF GAMING B760-PLUS WIFI Hovedkort",
        "price": 2290,
        "item": 6,
        "brand": "ASUS",
        "description": "Durable gaming motherboard designed for Intel processors with modern connectivity and expansion options.",
        "socket": "LGA1700",
        "chipset": "Intel B760",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard6.jpg"
    },
    {
        "name": "Asus ROG Strix Z890-F Gaming WIFI Hovedkort",
        "price": 5190,
        "item": 7,
        "brand": "ASUS",
        "description": "High-performance Intel gaming motherboard with DDR5 support and advanced connectivity.",
        "socket": "LGA1851",
        "chipset": "Intel Z890",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard7.jpg"
    },
    {
        "name": "Gigabyte B650E AORUS STEALTH ICE Hovedkort",
        "price": 3190,
        "item": 8,
        "brand": "Gigabyte",
        "description": "White gaming motherboard with AMD Ryzen support, DDR5 memory and PCIe 5.0 connectivity.",
        "socket": "AM5",
        "chipset": "AMD B650E",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard8.jpg"
    },
    {
        "name": "MSI MAG B650 TOMAHAWK WIFI Hovedkort",
        "price": 2490,
        "item": 9,
        "brand": "MSI",
        "description": "Gaming motherboard offering reliable AMD Ryzen support, DDR5 memory and built-in WiFi.",
        "socket": "AM5",
        "chipset": "AMD B650",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard9.jpg"
    },
    {
        "name": "MSI MPG X870E CARBON WIFI Hovedkort",
        "price": 6290,
        "item": 10,
        "brand": "MSI",
        "description": "Premium AMD gaming motherboard with advanced connectivity, DDR5 support and extensive expansion options.",
        "socket": "AM5",
        "chipset": "AMD X870E",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard10.jpg"
    },
    {
        "name": "ASRock B650M Pro RS Hovedkort",
        "price": 1490,
        "item": 11,
        "brand": "ASRock",
        "description": "Affordable Micro-ATX motherboard for AMD Ryzen systems with DDR5 memory support.",
        "socket": "AM5",
        "chipset": "AMD B650",
        "memory": "DDR5",
        "form_factor": "Micro-ATX",
        "image": "motherboard11.jpg"
    },
    {
        "name": "ASRock X870 Taichi Hovedkort",
        "price": 6990,
        "item": 12,
        "brand": "ASRock",
        "description": "High-end AMD motherboard designed for powerful gaming and workstation builds.",
        "socket": "AM5",
        "chipset": "AMD X870",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard12.jpg"
    },
    {
        "name": "Gigabyte Z790 AORUS ELITE AX Hovedkort",
        "price": 2790,
        "item": 13,
        "brand": "Gigabyte",
        "description": "Intel gaming motherboard with DDR5 memory, WiFi 6E and multiple M.2 storage connections.",
        "socket": "LGA1700",
        "chipset": "Intel Z790",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard13.jpg"
    },
    {
        "name": "MSI PRO Z790-P WIFI Hovedkort",
        "price": 2190,
        "item": 14,
        "brand": "MSI",
        "description": "Versatile Intel motherboard suitable for gaming and productivity with DDR5 memory and WiFi.",
        "socket": "LGA1700",
        "chipset": "Intel Z790",
        "memory": "DDR5",
        "form_factor": "ATX",
        "image": "motherboard14.jpg"
    },
    {
        "name": "ASUS PRIME B650M-A WIFI II Hovedkort",
        "price": 1790,
        "item": 15,
        "brand": "ASUS",
        "description": "Compact and affordable AMD motherboard with DDR5 support and integrated WiFi.",
        "socket": "AM5",
        "chipset": "AMD B650",
        "memory": "DDR5",
        "form_factor": "Micro-ATX",
        "image": "motherboard15.jpg"
   },
],


    
"CPU": [
    {
        "name": "AMD Ryzen 5 7500 Box",
        "price": 1990,
        "item": 1,
        "brand": "AMD",
        "description": "A 6-core processor suitable for gaming and everyday tasks.",
        "threads": 12,
        "cores": 6,
        "clockspeed": "3.7 GHz",
        "max_clockspeed": "5.0 GHz",
        "powerconsumption": "65 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen Threadripper 7970X Tray",
        "price": 26990,
        "item": 2,
        "brand": "AMD",
        "description": "High-end workstation processor designed for demanding professional workloads and multitasking.",
        "threads": 64,
        "cores": 32,
        "clockspeed": "4.0 GHz",
        "max_clockspeed": "5.3 GHz",
        "powerconsumption": "350 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 7 7700X3D CPU",
        "price": 3990,
        "item": 3,
        "brand": "AMD",
        "description": "Gaming-focused processor with 3D V-Cache technology for improved gaming performance.",
        "threads": 16,
        "cores": 8,
        "clockspeed": "4.0 GHz",
        "max_clockspeed": "4.5 GHz",
        "powerconsumption": "120 watt",
        "image": "",
    },
    {
        "name": "Intel Core Ultra 7 270K Plus 3.7GHz prosessor",
        "price": 4690,
        "item": 4,
        "brand": "Intel",
        "description": "High-performance desktop processor designed for gaming, productivity and demanding applications.",
        "threads": 24,
        "cores": 24,
        "clockspeed": "3.7 GHz",
        "max_clockspeed": "5.5 GHz",
        "powerconsumption": "125 watt",
        "image": "",
    },
    {
        "name": "Intel Core Ultra 5 250KF Plus 4.2GHz prosessor",
        "price": 3190,
        "item": 5,
        "brand": "Intel",
        "description": "Desktop processor offering strong performance for gaming and everyday computing.",
        "threads": 18,
        "cores": 18,
        "clockspeed": "4.2 GHz",
        "max_clockspeed": "5.3 GHz",
        "powerconsumption": "125 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 7 9850X3D prosessor",
        "price": 5990,
        "item": 6,
        "brand": "AMD",
        "description": "High-performance gaming processor with 3D V-Cache technology and 8 cores.",
        "threads": 16,
        "cores": 8,
        "clockspeed": "4.7 GHz",
        "max_clockspeed": "5.6 GHz",
        "powerconsumption": "120 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen Threadripper PRO 9955WX",
        "price": 19990,
        "item": 7,
        "brand": "AMD",
        "description": "Professional workstation processor designed for demanding workloads and advanced multitasking.",
        "threads": 32,
        "cores": 16,
        "clockspeed": "4.5 GHz",
        "max_clockspeed": "5.4 GHz",
        "powerconsumption": "350 watt",
        "image": "",
    },
    {
        "name": "Intel Core Ultra 9 285 CPU",
        "price": 6290,
        "item": 8,
        "brand": "Intel",
        "description": "Powerful desktop processor designed for demanding applications, productivity and multitasking.",
        "threads": 24,
        "cores": 24,
        "clockspeed": "2.5 GHz",
        "max_clockspeed": "5.6 GHz",
        "powerconsumption": "65 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 5 9600X prosessor",
        "price": 2490,
        "item": 9,
        "brand": "AMD",
        "description": "Modern 6-core processor suitable for gaming and everyday desktop use.",
        "threads": 12,
        "cores": 6,
        "clockspeed": "3.9 GHz",
        "max_clockspeed": "5.4 GHz",
        "powerconsumption": "65 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 7 9700X prosessor",
        "price": 3490,
        "item": 10,
        "brand": "AMD",
        "description": "8-core processor designed for gaming, content creation and demanding applications.",
        "threads": 16,
        "cores": 8,
        "clockspeed": "3.8 GHz",
        "max_clockspeed": "5.5 GHz",
        "powerconsumption": "65 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 9 9950X3D prosessor",
        "price": 7490,
        "item": 11,
        "brand": "AMD",
        "description": "High-end processor combining 16 cores with 3D V-Cache for gaming and demanding professional workloads.",
        "threads": 32,
        "cores": 16,
        "clockspeed": "4.3 GHz",
        "max_clockspeed": "5.7 GHz",
        "powerconsumption": "170 watt",
        "image": "",
    },
    {
        "name": "AMD Ryzen 5 5600 Box",
        "price": 1090,
        "item": 12,
        "brand": "AMD",
        "description": "Affordable 6-core processor suitable for gaming and everyday computing.",
        "threads": 12,
        "cores": 6,
        "clockspeed": "3.5 GHz",
        "max_clockspeed": "4.4 GHz",
        "powerconsumption": "65 watt",
        "image": "",
    },
    {
        "name": "Intel Core i5-14600K prosessor",
        "price": 2790,
        "item": 13,
        "brand": "Intel",
        "description": "14th generation desktop processor designed for gaming and multitasking.",
        "threads": 20,
        "cores": 14,
        "clockspeed": "3.5 GHz",
        "max_clockspeed": "5.3 GHz",
        "powerconsumption": "125 watt",
        "image": "",
    },
    {
        "name": "Intel Core i7-14700K prosessor",
        "price": 3990,
        "item": 14,
        "brand": "Intel",
        "description": "High-performance desktop processor suitable for gaming, streaming and content creation.",
        "threads": 28,
        "cores": 20,
        "clockspeed": "3.4 GHz",
        "max_clockspeed": "5.6 GHz",
        "powerconsumption": "125 watt",
        "image": "",
    },
    {
        "name": "Intel Core Ultra 7 265K prosessor",
        "price": 3790,
        "item": 15,
        "brand": "Intel",
        "description": "Modern desktop processor designed for high-performance gaming and productivity.",
        "threads": 20,
        "cores": 20,
        "clockspeed": "3.9 GHz",
        "max_clockspeed": "5.5 GHz",
        "powerconsumption": "125 watt",
        "image": "",
    },
],


    "GPU": [
        {"name": "ASUS Dual GeForce RTX 3050 V2 OC", "price": 2190, "item": 1},
        {"name": "ASUS Prime Radeon RX 9070 GRE EVO OC Edition 12 GB", "price": 5490, "item": 2},
        {"name": "Gigabyte GeForce RTX 5090 WINDFORCE OC", "price": 31990, "item": 3},
        {"name": "Gigabyte Radeon RX 9070 GRE GAMING OC", "price": 5690, "item": 4},
        {"name": "Gainward GeForce RTX 5060 Ti Ghost", "price": 4690, "item": 5},
        {"name": "ASUS UGen Intel Arc Pro B70 32GB", "price": 7990, "item": 6},
        {"name": "Asrock Intel Arc B570 Challenger 10GB", "price": 1990, "item": 7},
        {"name": "PNY GeForce RTX 5060 Ti OC Dual Fan", "price": 4590, "item": 8},
        {"name": "MSI GeForce RTX 5070 Ti GAMING TRIO OC", "price": 11990, "item": 9},
        {"name": "ASUS TUF Gaming GeForce RTX 5080 OC", "price": 17990, "item": 10},
        {"name": "Zotac GeForce RTX 5070 Twin Edge OC", "price": 6490, "item": 11},
        {"name": "Sapphire Pulse Radeon RX 9070 XT 16GB", "price": 74, "item": 12},
        {"name": "PowerColor Hellhound Radeon RX 9060 XT 16GB", "price": 4690, "item": 13},
        {"name": "Gigabyte GeForce RTX 5060 WINDFORCE OC 8GB", "price": 3490, "item": 14},
        {"name": "MSI GeForce RTX 4060 VENTUS 2X BLACK OC", "price": 2990, "item": 15},
    ],

    "PSU": [
        {"name": "Phanteks AMP GH 650W PSU", "price": 890, "item": 1},
        {"name": "Corsair RM850e 850W 80+ Gold PSU", "price": 1390, "item": 2},
        {"name": "be quiet! Straight Power 12 1000W PSU", "price": 2290, "item": 3},
        {"name": "Seasonic FOCUS GX-750 750W PSU", "price": 1490, "item": 4},
        {"name": "MSI MAG A750GL PCIE5 750W PSU", "price": 990, "item": 5},
        {"name": "ASUS ROG Thor 1200W Platinum II PSU", "price": 3990, "item": 6},
        {"name": "Cooler Master MWE Gold 850 V2 PSU", "price": 1090, "item": 7},
        {"name": "Gigabyte UD850GM PG5 850W PSU", "price": 1090, "item": 8},
        {"name": "Corsair RM1000x 1000W 80+ Gold PSU", "price": 2090, "item": 9},
        {"name": "Seasonic PRIME TX-1000 1000W PSU", "price": 3490, "item": 10},
        {"name": "be quiet! Pure Power 12 M 750W PSU", "price": 1190, "item": 11},
        {"name": "NZXT C850 850W 80+ Gold PSU", "price": 1490, "item": 12},
        {"name": "Thermaltake Toughpower GF3 1200W PSU", "price": 2290, "item": 13},
        {"name": "EVGA SuperNOVA 850 G6 850W PSU", "price": 1590, "item": 14},
        {"name": "Fractal Design Ion+ 2 Platinum 760W PSU", "price": 1790, "item": 15},
    ],

    "SSD": [
        {"name": "Samsung 990 PRO 2TB NVMe SSD", "price": 2790, "item": 1},
        {"name": "WD Black SN850X 1TB NVMe SSD", "price": 1490, "item": 2},
        {"name": "Crucial T500 2TB NVMe SSD", "price": 2390, "item": 3},
        {"name": "Kingston NV3 1TB NVMe SSD", "price": 890, "item": 4},
        {"name": "Corsair MP700 PRO 2TB PCIe 5.0 SSD", "price": 3490, "item": 5},
        {"name": "Seagate FireCuda 530 1TB NVMe SSD", "price": 1790, "item": 6},
        {"name": "Lexar NM790 2TB NVMe SSD", "price": 1890, "item": 7},
        {"name": "Solidigm P44 Pro 1TB NVMe SSD", "price": 1390, "item": 8},
        {"name": "Samsung 980 PRO 1TB NVMe SSD", "price": 1590, "item": 9},
        {"name": "WD Black SN770 500GB NVMe SSD", "price": 690, "item": 10},
        {"name": "Crucial P3 Plus 2TB NVMe SSD", "price": 1590, "item": 11},
        {"name": "Kingston KC3000 2TB NVMe SSD", "price": 2290, "item": 12},
        {"name": "Samsung 870 EVO 1TB SATA SSD", "price": 1290, "item": 13},
        {"name": "Crucial MX500 500GB SATA SSD", "price": 790, "item": 14},
        {"name": "SanDisk Ultra 3D 1TB SATA SSD", "price": 1090, "item": 15},
    ],

    "HARDDRIVE": [
        {"name": "Seagate BarraCuda 2TB Harddisk", "price": 790, "item": 1},
        {"name": "WD Blue 4TB Harddisk", "price": 1290, "item": 2},
        {"name": "Toshiba P300 3TB Harddisk", "price": 990, "item": 3},
        {"name": "Seagate IronWolf 8TB Harddisk", "price": 2490, "item": 4},
        {"name": "WD Red Plus 6TB Harddisk", "price": 1890, "item": 5},
        {"name": "Seagate Exos X18 16TB Harddisk", "price": 4290, "item": 6},
        {"name": "Toshiba N300 10TB Harddisk", "price": 2990, "item": 7},
        {"name": "WD Gold 12TB Harddisk", "price": 3690, "item": 8},
        {"name": "Seagate BarraCuda 1TB Harddisk", "price": 590, "item": 9},
        {"name": "WD Blue 2TB Harddisk", "price": 790, "item": 10},
        {"name": "Toshiba X300 6TB Harddisk", "price": 1790, "item": 11},
        {"name": "Seagate IronWolf Pro 12TB Harddisk", "price": 3590, "item": 12},
        {"name": "WD Red Pro 8TB Harddisk", "price": 2690, "item": 13},
        {"name": "Seagate Exos X20 20TB Harddisk", "price": 4990, "item": 14},
        {"name": "WD Purple 4TB Harddisk", "price": 1290, "item": 15},
    ],

    "RAM": [
        {"name": "Corsair Vengeance 32GB DDR5-6000 RAM", "price": 1990, "item": 1},
        {"name": "G.Skill Trident Z5 RGB 32GB DDR5-6400 RAM", "price": 2390, "item": 2},
        {"name": "Kingston FURY Beast 16GB DDR5-5600 RAM", "price": 990, "item": 3},
        {"name": "Crucial Pro 64GB DDR5-5600 RAM", "price": 3790, "item": 4},
        {"name": "TeamGroup T-Force Delta RGB 32GB DDR5-6000 RAM", "price": 1890, "item": 5},
        {"name": "Patriot Viper Venom 16GB DDR5-6000 RAM", "price": 1090, "item": 6},
        {"name": "Corsair Dominator Titanium 64GB DDR5-6600 RAM", "price": 5490, "item": 7},
        {"name": "ADATA XPG Lancer 32GB DDR5-6000 RAM", "price": 1790, "item": 8},
        {"name": "G.Skill Ripjaws S5 32GB DDR5-5600 RAM", "price": 1690, "item": 9},
        {"name": "Kingston FURY Renegade 32GB DDR5-6400 RAM", "price": 2190, "item": 10},
        {"name": "Corsair Vengeance RGB 64GB DDR5-6000 RAM", "price": 3990, "item": 11},
        {"name": "Crucial 16GB DDR4-3200 RAM", "price": 590, "item": 12},
        {"name": "G.Skill Ripjaws V 32GB DDR4-3600 RAM", "price": 1190, "item": 13},
        {"name": "Corsair Vengeance LPX 16GB DDR4-3200 RAM", "price": 690, "item": 14},
        {"name": "TeamGroup T-Create Expert 32GB DDR5-6000 RAM", "price": 1790, "item": 15},
    ],

    "CASE": [
        {"name": "Fractal Design North Kabinett", "price": 1990, "item": 1},
        {"name": "NZXT H5 Flow Kabinett", "price": 1190, "item": 2},
        {"name": "Lian Li O11 Dynamic EVO Kabinett", "price": 1790, "item": 3},
        {"name": "Corsair 4000D Airflow Kabinett", "price": 990, "item": 4},
        {"name": "Phanteks Eclipse G360A Kabinett", "price": 990, "item": 5},
        {"name": "be quiet! Pure Base 500DX Kabinett", "price": 1190, "item": 6},
        {"name": "Cooler Master MasterBox TD500 Mesh Kabinett", "price": 1190, "item": 7},
        {"name": "Montech AIR 903 MAX Kabinett", "price": 890, "item": 8},
        {"name": "Fractal Design Meshify 2 Kabinett", "price": 1890, "item": 9},
        {"name": "Lian Li Lancool 216 Kabinett", "price": 1290, "item": 10},
        {"name": "NZXT H9 Flow Kabinett", "price": 1790, "item": 11},
        {"name": "Corsair 5000D Airflow Kabinett", "price": 1790, "item": 12},
        {"name": "Phanteks NV5 Kabinett", "price": 1190, "item": 13},
        {"name": "be quiet! Silent Base 802 Kabinett", "price": 1990, "item": 14},
        {"name": "Antec C8 Kabinett", "price": 1590, "item": 15},
    ],

    "CPUCOOLER": [
        {"name": "Noctua NH-D15 CPU-kjøler", "price": 1490, "item": 1},
        {"name": "be quiet! Dark Rock Pro 5 CPU-kjøler", "price": 1290, "item": 2},
        {"name": "Arctic Liquid Freezer III 360 CPU-kjøler", "price": 1390, "item": 3},
        {"name": "Corsair iCUE H150i Elite 360mm CPU-kjøler", "price": 2290, "item": 4},
        {"name": "DeepCool AK620 CPU-kjøler", "price": 690, "item": 5},
        {"name": "Thermalright Peerless Assassin 120 SE CPU-kjøler", "price": 350, "item": 6},
        {"name": "NZXT Kraken Elite 280 CPU-kjøler", "price": 2990, "item": 7},
        {"name": "Cooler Master Hyper 212 Black Edition CPU-kjøler", "price": 450, "item": 8},
        {"name": "Noctua NH-U12S CPU-kjøler", "price": 990, "item": 9},
        {"name": "Noctua NH-L9i CPU-kjøler", "price": 690, "item": 10},
        {"name": "DeepCool LS720 CPU-kjøler", "price": 1690, "item": 11},
        {"name": "Arctic Freezer 36 CPU-kjøler", "price": 400, "item": 12},
        {"name": "Corsair iCUE H100i Elite 240mm CPU-kjøler", "price": 1790, "item": 13},
        {"name": "Thermalright Phantom Spirit 120 SE CPU-kjøler", "price": 450, "item": 14},
        {"name": "be quiet! Pure Rock 2 CPU-kjøler", "price": 450, "item": 15},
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

            if action == "profile":
                return redirect("/profile")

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

@app.route("/product/<category>/<int:item>")
def product_info(category, item):

    if category not in PRODUCTS:
        return redirect("/home")

    product = next(
        (p for p in PRODUCTS[category] if p["item"] == item),
        None
    )

    if product is None:
        return redirect("/home")

    return render_template("productinfo.html", product=product, PRODUCTS=PRODUCTS, category=category)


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




@app.route("/profile", methods=["GET", "POST"])
def profile():
    if request.method == "POST":
        action = request.form.get("action")
        username = request.form.get("username") 
        password = request.form.get("password")

        if action == "refresh":
            return redirect("/home")

        if "user_id" not in session:
            return redirect("/home")
        pass

    return render_template("profile.html")

        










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
