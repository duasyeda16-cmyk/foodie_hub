from flask import Flask, render_template

app = Flask(__name__)

menu_items = [
    {"name": "Chicken Biryani", "price": "350", "img": "biryani.jpg", "cat": "Desi Food", "desc": "Karachi ki mashoor spicy biryani"},
    {"name": "Beef Haleem", "price": "450", "img": "haleem.jpg", "cat": "Desi Food", "desc": "Slow cooked creamy haleem"},
    {"name": "Chicken Karahi", "price": "1200", "img": "karhai.jpg", "cat": "Desi Food", "desc": "Desi ghee wali special karahi"},
    {"name": "Chicken Korma", "price": "650", "img": "korma.jpg", "cat": "Desi Food", "desc": "Shahi creamy korma"},
    {"name": "Zinger Burger", "price": "550", "img": "burger.jpg", "cat": "Fast Food", "desc": "Crispy zinger with mayo sauce"},
    {"name": "Chicken Pizza", "price": "999", "img": "pizza.jpg", "cat": "Fast Food", "desc": "Cheese burst tikka pizza"},
    {"name": "Club Sandwich", "price": "450", "img": "clubsandwich.jpg", "cat": "Fast Food", "desc": "Double layer club sandwich"},
    {"name": "Spring Rolls", "price": "350", "img": "roll.jpg", "cat": "Fast Food", "desc": "Crispy golden rolls"},
    {"name": "Cone Ice Cream", "price": "200", "img": "coneicecream.jpg", "cat": "Desserts", "desc": "Chocolate cone"},
    {"name": "Cup Ice Cream", "price": "250", "img": "cupicecream.jpg", "cat": "Desserts", "desc": "Vanilla cup with toppings"},
    {"name": "Plate Ice Cream", "price": "300", "img": "plateicecreamjpg.jpg", "cat": "Desserts", "desc": "Special plate ice cream"},
]

@app.route('/')
def home():
    return render_template("menu.html", items=menu_items)

if __name__ == "__main__":
    app.run(debug=True)