from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "nutrinest_secret_key"


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/products")
def products():
    return render_template("products.html")

@app.route("/almonds")
def almonds():
    return render_template("almonds.html")

@app.route("/cashews")
def cashews():
    return render_template("cashews.html")

@app.route("/walnuts")
def walnuts():
    return render_template("walnuts.html")

@app.route("/kiwi")
def kiwi():
    return render_template("kiwi.html")

@app.route("/pista")
def pista():
    return render_template("pista.html")

@app.route("/dates")
def dates():
    return render_template("dates.html")

@app.route("/drygrapes")
def drygrapes():
    return render_template("drygrapes.html")

@app.route("/pumpkin")
def pumpkin():
    return render_template("pumpkin.html")


@app.route("/add_to_cart/<product>")
def add_to_cart(product):

    if "cart" not in session:
        session["cart"] = []

    cart = session["cart"]
    cart.append(product)

    session["cart"] = cart

    return redirect(request.referrer)

@app.route("/cart")
def cart():

    cart_items = session.get("cart", [])

    return render_template("cart.html", cart=cart_items)


@app.route("/remove_from_cart/<int:index>")
def remove_from_cart(index):

    cart = session.get("cart", [])

    if index < len(cart):
        cart.pop(index)

    session["cart"] = cart

    return redirect(url_for("cart"))


@app.route("/checkout/<product>")
def checkout(product):
    return render_template("checkout.html", product=product)


@app.route("/blogs")
def blogs():
    return render_template("blogs.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        phone = request.form["phone"]
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        with open("messages.txt", "a") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Email: {email}\n")
            file.write(f"Phone: {phone}\n")
            file.write(f"Message: {message}\n")
            file.write("-" * 40 + "\n")

        return "<h2>Message Sent Successfully! 😊</h2>"

    return render_template("contact.html")


@app.route("/order", methods=["POST"])
def order():

    product = request.form["product"]
    name = request.form["name"]
    phone = request.form["phone"]
    address = request.form["address"]
    quantity = request.form["quantity"]

    conn = sqlite3.connect("nutrinest.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders(product, name, phone, address, quantity)
        VALUES (?, ?, ?, ?, ?)
    """, (product, name, phone, address, quantity))

    conn.commit()
    conn.close()

    return render_template(
        "success.html",
        name=name,
        product=product,
        quantity=quantity
    )


if __name__ == "__main__":
    app.run(debug=True)