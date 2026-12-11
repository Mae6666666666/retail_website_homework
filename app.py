from flask import Flask, render_template, abort, jsonify, request
import os
import pymysql

app = Flask(__name__)

clothes_list = [
    {"id": 1, "name": "Zip-up Hoodie",           "price": 9.95,  "image": "item_1.png"},
    {"id": 2, "name": "Teal Wings T-shirt",      "price": 15.55, "image": "item_2.png"},
    {"id": 3, "name": "Lace-up Long Sleeve Top", "price": 7.50,  "image": "item_3.png"},
    {"id": 4, "name": "Guitar Print Top",        "price": 10.00, "image": "item_4.png"},
]


def get_db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


def init_db():
    with get_db() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clothes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                price VARCHAR(255) NOT NULL
            )
        """)
        


@app.route("/")
def homepage():
    return render_template("homepage.html", clothes_list=clothes_list)

@app.route("/item/<int:item_id>")
def view_item(item_id):
    for item in clothes_list:
        if item["id"] == item_id:
            return render_template("view_item.html", clothes=item)
    abort(404) 

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)