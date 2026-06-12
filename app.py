from flask import Flask, render_template

app = Flask(__name__)

fruits = [
    {
        "name": "Premium Apples",
        "price": "₹120/kg",
        "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=800"
    },
    {
        "name": "Fresh Bananas",
        "price": "₹60/dozen",
        "image": "https://images.unsplash.com/photo-1603833665858-e61d17a86224?w=800"
    },
    {
        "name": "Organic Oranges",
        "price": "₹90/kg",
        "image": "https://images.unsplash.com/photo-1547514701-42782101795e?w=800"
    },
    {
        "name": "Dragon Fruit",
        "price": "₹180/kg",
        "image": "https://images.unsplash.com/photo-1526318472351-c75fcf070305?w=800"
    }
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        fruits=fruits
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
