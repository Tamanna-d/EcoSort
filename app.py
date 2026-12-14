
from flask import Flask, jsonify, render_template, request



app = Flask(__name__)

# Waste classification database


WASTE_DATA = {

    "plastic": {
        "keywords": [
            "plastic bottle", "water bottle", "pet bottle",
            "plastic bag", "shopping bag", "plastic container",
            "milk bottle", "shampoo bottle", "plastic cup",
            "food container", "plastic packaging","plastic wrap","plastic film","plastic tray","plastic tub","plastic jar","plastic lid","bottle cap","plastic straw","plastic spoon","plastic fork"
        ],
        "category": "Plastic",
        "icon": "🧴",
        "disposal": "Empty and clean the item where required. "
                    "Check local plastic recycling rules.",
        "color": "#DCEEFF"
    },

    "paper": {
        "keywords": [
            "newspaper", "cardboard box", "cardboard",
            "magazine", "notebook", "paper bag",
            "office paper", "egg carton", "paper packaging","paper cup","paper plate","paper towel","paper napkin","paperboard","paper packaging","paper carton"
        ],
        "category": "Paper",
        "icon": "📄",
        "disposal": "Keep paper dry and clean. "
                    "Separate food-contaminated paper.",
        "color": "#FFF0CC"
    },

    "metal": {
        "keywords": [
            "soda can", "soft drink can", "pop can",
            "coke can", "pepsi can", "beer can",
            "aluminium can", "aluminum can",
            "tin can", "metal can", "food can",
            "steel can", "metal container",
            "aluminium foil", "aluminum foil"
        ],
        "category": "Metal",
        "icon": "🥫",
        "disposal": "Empty the container and check whether "
                    "your local recycling collection accepts it.",
        "color": "#E5E7EB"
    },

    "glass": {
        "keywords": [
            "glass bottle", "glass jar", "jam jar",
            "pickle jar", "glass container",
            "sauce bottle", "glass packaging"
        ],
        "category": "Glass",
        "icon": "🍾",
        "disposal": "Keep glass separate and follow "
                    "local glass collection requirements.",
        "color": "#D9F5E5"
    },

    "organic": {
        "keywords": [
            "banana peel", "apple core", "orange peel",
            "potato peel", "vegetable scraps",
            "fruit scraps", "food waste", "leftover food",
            "egg shells", "tea leaves", "coffee grounds","plant trimmings", "yard waste", "grass clippings","organic waste"
        ],
        "category": "Organic",
        "icon": "🍌",
        "disposal": "Suitable food scraps can be composted. "
                    "Keep non-compostable materials separate.",
        "color": "#F2E5D5"
    },

    "ewaste": {
        "keywords": [
            "mobile phone", "old phone", "smartphone",
            "laptop", "computer", "keyboard",
            "mouse", "charger", "earphones",
            "headphones", "battery", "remote control",
            "electronic device"
        ],
        "category": "E-waste / Special collection",
        "icon": "🔋",
        "disposal": "Take electronics and batteries to "
                    "an authorised collection facility.",
        "color": "#E9DDFB"
    }
}



def classify_waste(item):

    item = item.lower().strip()

    for key, data in WASTE_DATA.items():

        for keyword in data["keywords"]:

            if keyword in item:
                return {
                    "found": True,
                    "category": data["category"],
                    "icon": data["icon"],
                    "disposal": data["disposal"],
                    "color": data["color"],
                    "item": item
                }

    return {
        "found": False,
        "category": "Unknown",
        "icon": "❓",
        "disposal": "We couldn't confidently identify this item. "
                    "Please check its material and local disposal rules.",
        "item": item
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/classify", methods=["POST"])
def classify():

    data = request.get_json(silent=True) or {}
    item = data.get("item", "")

    if not isinstance(item, str) or not item.strip():
        return jsonify({"error": "Please enter an item name."}), 400

    result = classify_waste(item)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
