from flask import Flask, render_template, request, redirect, session
import sqlite3
import os
from dotenv import load_dotenv
from google import genai

# ---------------- LOAD ENV ----------------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ---------------- APP ----------------
app = Flask(__name__)
app.secret_key = "smartcart123"

# ---------------- PRODUCTS ----------------
products = {
    1: {
        "id": 1,
        "name": "Gaming Laptop",
        "price": 250000,
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600"
    },

    2: {
        "id": 2,
        "name": "Wireless Headphones",
        "price": 12000,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"
    },

    3: {
        "id": 3,
        "name": "Smart Watch",
        "price": 18000,
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"
    }
}

# ---------------- HOME ----------------
@app.route("/")
def home():
    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products LIMIT 4")
    featured_products = cursor.fetchall()
    conn.close()

    return render_template("home.html", products=featured_products)


# ---------------- PRODUCTS ----------------
@app.route("/product")
def product():

    search = request.args.get("search", "").lower()

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if search:
        cursor.execute(
            "SELECT * FROM products WHERE LOWER(name) LIKE ?",
            ('%' + search + '%',)
        )
    else:
        cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    return render_template(
        "product.html",
        products=products
    )

# ---------------- CART ----------------
@app.route("/cart")
def cart():

    cart_items = []
    total = 0

    if "cart" in session:

        conn = sqlite3.connect("smartcart.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        added = []

        for product_id in session["cart"]:

            if product_id not in added:

                cursor.execute(
                    "SELECT * FROM products WHERE id = ?",
                    (product_id,)
                )

                product = cursor.fetchone()

                if product:

                    product = dict(product)

                    quantity = session["cart"].count(product_id)

                    product["quantity"] = quantity

                    cart_items.append(product)

                    total += product["price"] * quantity

                    added.append(product_id)

        conn.close()

    # Debug (Temporary)
    print("Session Cart:", session.get("cart"))
    print("Cart Items:", cart_items)
    print("Total:", total)

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )
    
# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("smartcart.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = user[1]
            return redirect("/")

        return "Invalid Email or Password"

    return render_template("login.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("smartcart.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


# ---------------- LOGOUT ----------------
# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/")


# ---------------- PROFILE ----------------
@app.route("/profile")
def profile():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE name=?",
        (session["user"],)
    )

    user = cursor.fetchone()

    conn.close()

    return render_template(
        "profile.html",
        user=user
    )

# ---------------- MY ORDERS ----------------
@app.route("/my-orders")
def my_orders():

    if "user" not in session:
        return redirect("/login")

    return render_template("orders.html")
# ---------------- ADD TO CART ----------------
@app.route("/add-to-cart/<int:id>")
def add_to_cart(id):

    if "cart" not in session:
        session["cart"] = []

    cart = session["cart"]
    cart.append(id)

    session["cart"] = cart

    print("Added Product ID:", id)
    print("Session Cart:", session["cart"])

    return redirect("/cart")


# ---------------- REMOVE FROM CART ----------------
@app.route("/remove-from-cart/<int:id>")
def remove_from_cart(id):

    if "cart" in session:

        cart = session["cart"]

        # صرف ایک Quantity Remove ہوگی
        if id in cart:
            cart.remove(id)

        session["cart"] = cart

    return redirect("/cart")




# ---------------- INCREASE QUANTITY ----------------
@app.route("/increase/<int:id>")
def increase(id):

    if "cart" not in session:
        session["cart"] = []

    session["cart"].append(id)

    return redirect("/cart")


# ---------------- CHECKOUT ----------------
@app.route("/checkout", methods=["GET", "POST"])
def checkout():

    cart = session.get("cart", [])

    cart_items = []
    total = 0

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    added = []

    for product_id in cart:

        if product_id not in added:

            cursor.execute(
                "SELECT * FROM products WHERE id=?",
                (product_id,)
            )

            product = cursor.fetchone()

            if product:

                product = dict(product)

                quantity = cart.count(product_id)

                product["quantity"] = quantity

                total += product["price"] * quantity

                cart_items.append(product)

                added.append(product_id)

    conn.close()

    if request.method == "POST":

        fullname = request.form.get("fullname")
        email = request.form.get("email")
        phone = request.form.get("phone")
        address = request.form.get("address")
        payment = request.form.get("payment")

        print("Selected Payment Method:", payment)

        # Future:
        # یہاں بعد میں Database میں Order Save کریں گے

        # Empty Cart
        session.pop("cart", None)

        return render_template(
            "success.html",
            fullname=fullname,
            payment=payment
        )

    return render_template(
        "checkout.html",
        cart_items=cart_items,
        total=total
    )
# ---------------- AI RECOMMENDATION ----------------
@app.route("/ai", methods=["GET", "POST"])
def ai():

    answer = ""
    question = ""

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        product_info = """
You are SmartCart AI Assistant.

You ONLY recommend products available in SmartCart.

Our Store Products:

1. Gaming Laptop
Price: Rs.250000
Best for Programming, Gaming and AI Development.

2. Wireless Headphones
Price: Rs.12000
Noise Cancellation, Premium Sound Quality.

3. Smart Watch
Price: Rs.18000
Fitness Tracking, Heart Rate Monitor, Notifications.

Rules:

Rules:

- Recommend ONLY products available in SmartCart.

- If customer asks for comparison,
compare available products.

- If customer asks:
"Which product is best?"
Explain clearly.

- If customer has a budget,
recommend the nearest product.

- If customer asks for Gaming,
Programming,
Office Work,
Fitness,
Music,
Daily Use,
recommend accordingly.

- Keep answers short,
friendly,
professional,
and easy to understand.

- Never recommend products outside SmartCart.
"""

        try:

            client = genai.Client(api_key=GEMINI_API_KEY)

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=f"""
{product_info}

Customer Question:
{question}
"""
            )

            if hasattr(response, "text") and response.text:
                answer = response.text
            else:
                answer = "Sorry, I couldn't generate a response."

        except Exception as e:

            if "503" in str(e):

                answer = """
🤖 SmartCart AI is temporarily busy.

⏳ Google AI servers are experiencing high demand.

Please try again after a few minutes.
"""

            else:

                answer = f"Error: {str(e)}"

    return render_template(
        "ai.html",
        answer=answer,
        question=question
    )

@app.route("/recommend/<int:id>")
def recommend(id):

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    )

    product = cursor.fetchone()

    conn.close()

    if not product:
        return redirect("/product")

    product = dict(product)

    recommendation = ""

    try:

        client = genai.Client(api_key=GEMINI_API_KEY)

        prompt = f"""
You are SmartCart AI.

Customer is viewing this product:

Product Name:
{product['name']}

Price:
Rs. {product['price']}

Write:

1. Why should the customer buy this product?
2. Best use case.
3. Advantages.
4. Who should buy it?

Keep the answer under 120 words.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        if hasattr(response, "text") and response.text:
            recommendation = response.text
        else:
            recommendation = "No recommendation available."

    except Exception:

        recommendation = """
🤖 AI Recommendation is temporarily unavailable.

Please try again later.
"""

    return render_template(
        "recommend.html",
        product=product,
        recommendation=recommendation
    )
# ---------------- ADMIN ----------------
@app.route("/admin")
def admin():

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    return render_template(
        "admin.html",
        products=products
    )

@app.route("/analytics")
def analytics():

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Total Products
    cursor.execute("SELECT COUNT(*) FROM products")
    total_products = cursor.fetchone()[0]

    # Total Users
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    conn.close()

    # Demo Values
    total_orders = 25
    total_sales = 785000

    return render_template(
        "analytics.html",
        total_products=total_products,
        total_users=total_users,
        total_orders=total_orders,
        total_sales=total_sales
    )
# ---------------- ADD PRODUCT ----------------
@app.route("/add-product", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        name = request.form["name"]
        price = int(request.form["price"])
        image = request.form["image"]

        conn = sqlite3.connect("smartcart.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO products(name, price, image) VALUES(?,?,?)",
            (name, price, image)
        )

        conn.commit()
        conn.close()

        return redirect("/admin")

    return render_template("add_product.html")
# ---------------- DELETE PRODUCT ----------------
@app.route("/delete-product/<int:id>")
def delete_product(id):

    conn = sqlite3.connect("smartcart.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/admin")
# ---------------- EDIT PRODUCT ----------------
@app.route("/edit-product/<int:id>", methods=["GET", "POST"])
def edit_product(id):

    conn = sqlite3.connect("smartcart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        price = int(request.form["price"])
        image = request.form["image"]

        cursor.execute("""
            UPDATE products
            SET name=?, price=?, image=?
            WHERE id=?
        """, (name, price, image, id))

        conn.commit()
        conn.close()

        return redirect("/admin")

    cursor.execute("SELECT * FROM products WHERE id=?", (id,))
    product = cursor.fetchone()

    conn.close()

    return render_template("edit_product.html", product=product)
# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)