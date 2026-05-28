from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)



users = []

market_items = [
    {"name": "Tomato", "category": "Vegetable", "price": 40, "stock": 20, "seller": "Farmer A"},
    {"name": "Wheat Seeds", "category": "Seeds", "price": 120, "stock": 15, "seller": "Company"},
    {"name": "Hoe Tool", "category": "Tools", "price": 300, "stock": 10, "seller": "Farmer B"}
]

daily_tasks = [
    {"task": "Water the crops", "time": "6:00 AM"},
    {"task": "Apply fertilizer", "time": "10:00 AM"},   
    {"task": "Check for pests", "time": "2:00 PM"},
    {"task": "Harvest ripe crops", "time": "5:00 PM"},
    {"task": "Market produce", "time": "6:00 PM"}
]

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register_user', methods=['POST'])
def register_user():
    username = request.form['username']
    password = request.form['password']
    users.append({"username": username, "password": password})
    return redirect(url_for('login'))

@app.route('/login_user', methods=['POST'])
def login_user():
    username = request.form['username']
    password = request.form['password']

    for user in users:
        if user["username"] == username and user["password"] == password:
            return redirect(url_for('home'))

    return "Invalid Login! Go back and try again."



@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')


@app.route('/farmer')
def farmer():
    return render_template('farmer.html', tasks=daily_tasks)

# Search crop / plantation plan
@app.route('/search_crop', methods=['POST'])
def search_crop():
    crop_name = request.form['crop_name'].lower()

    crop_database = {
        "tomato": {
            "soil": "Loamy",
            "season": "Summer",
            "water": "30 units",
            "budget": "₹2000",
            "plan": "Prepare raised beds, sow seeds in nursery, transplant after 3 weeks, irrigate regularly, and apply fertilizer weekly.",
            "seeds": "Tomato hybrid seeds",
            "tools": "Hoe, Watering Can, Sprayer, Hand Trowel",
            "inputs": "Organic compost, NPK fertilizer, Mulching sheet"
        },
        "potato": {
            "soil": "Sandy",    
            
            
            "season": "Winter",
            "water": "25 units",
            "budget": "₹1500",
            "plan": "Plant seed potatoes in rows, maintain spacing, irrigate moderately, and monitor pests regularly.",
            "seeds": "Certified seed potatoes",
            "tools": "Hoe, Spade, Irrigation Pipe, Sprayer",
            "inputs": "Farmyard manure, Potash fertilizer, Fungicide"
        },
        "wheat": {
            "soil": "Clay",
            "season": "Winter",
            "water": "20 units",
            "budget": "₹1800",
            "plan": "Sow seeds evenly in field, ensure proper drainage, irrigate at key growth stages, and weed periodically.",
            "seeds": "Wheat certified seeds",
            "tools": "Seed Drill, Sickle, Hoe, Water Pump",
            "inputs": "Urea, DAP fertilizer, Organic manure"
        },
        "cabbage": {
            "soil": "Loamy",
            "season": "Winter",
            "water": "28 units",
            "budget": "₹2200",
            "plan": "Prepare fertile beds, transplant seedlings, maintain moisture, and protect against leaf pests.",
            "seeds": "Cabbage hybrid seeds",
            "tools": "Hand Trowel, Hoe, Watering Can, Sprayer",
            "inputs": "Compost, Nitrogen fertilizer, Pest control spray"
        }
    }

    crop_info = crop_database.get(crop_name)

    return render_template('farmer.html', crop_info=crop_info, searched_crop=crop_name, tasks=daily_tasks)


@app.route('/crop_recommend', methods=['POST'])
def crop_recommend():
    fertility = request.form['fertility']
    budget = int(request.form['budget'])
    season = request.form['season']
    soil = request.form['soil']
    water = int(request.form['water'])
    veg_type = request.form['veg_type']

    crops = [
        {"name": "Tomato", "soil": "Loamy", "season": "Summer", "water": 30, "budget": 2000, "profit": 5000},
        {"name": "Potato", "soil": "Sandy", "season": "Winter", "water": 25, "budget": 1500, "profit": 4500},
        {"name": "Wheat", "soil": "Clay", "season": "Winter", "water": 20, "budget": 1800, "profit": 4000},
        {"name": "Cabbage", "soil": "Loamy", "season": "Winter", "water": 28, "budget": 2200, "profit": 4800}
    ]

    best_crop = None
    best_score = 0

    for crop in crops:
        if crop["soil"] == soil and crop["season"] == season and crop["water"] <= water and crop["budget"] <= budget:
            score = crop["profit"] / (crop["water"] + crop["budget"])   
            if score > best_score:
                best_score = score
                best_crop = crop

    if best_crop:
        plantation_plan = f"Plant {best_crop['name']} in rows with proper irrigation and weekly monitoring."
    else:
        plantation_plan = "No suitable crop found."

    return render_template('farmer.html', recommended=best_crop, plan=plantation_plan, tasks=daily_tasks)



@app.route('/marketplace')
def marketplace():
    return render_template('marketplace.html', items=market_items)

@app.route('/sell_item', methods=['POST'])
def sell_item():
    name = request.form['name']
    category = request.form['category']
    price = int(request.form['price'])
    stock = int(request.form['stock'])
    seller = request.form['seller']

    market_items.append({
        "name": name,
        "category": category,
        "price": price,
        "stock": stock,
        "seller": seller
    })
    return redirect(url_for('marketplace'))

@app.route('/buy_item/<int:item_id>', methods=['POST'])
def buy_item(item_id):
    payment = request.form['payment']

    if market_items[item_id]["stock"] > 0:
        market_items[item_id]["stock"] -= 1
        return f"Order placed successfully using {payment}! Remaining stock: {market_items[item_id]['stock']}"
    else:
        return "Item out of stock!"



if __name__ == '__main__':
    app.run(debug=True)