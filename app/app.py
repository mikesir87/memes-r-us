import random
from flask import Flask, render_template, url_for
app = Flask(__name__)

# The message shown at the top of the page
MESSAGE = "Welcome to Memes R Us! Earth's Biggest Meme Selection"

# Our catalog. Each visit to "/" features one of these at random.
MEMES = [
    {
        "title": "Distracted Developer: Passing Build Edition",
        "file": "memes/distracted-dev.svg",
        "alt": "A developer ignores a passing build to stare at a shiny new framework",
        "stars": 5,
        "reviews": 1337,
        "price": "$0.00",
    },
    {
        "title": "This Is Fine: Production Outage Edition",
        "file": "memes/this-is-fine.svg",
        "alt": "A dog sits calmly in a burning room",
        "stars": 4,
        "reviews": 2048,
        "price": "$0.00",
    },
    {
        "title": "Checkout Stonks: 47 Items In Cart Edition",
        "file": "memes/stonks-cart.svg",
        "alt": "A smug figure beside a rising chart and a full shopping cart",
        "stars": 5,
        "reviews": 404,
        "price": "$0.00",
    },
]

# This function will be run whenever requests to "/" are made by the browser.
# The HTML returned from here will be sent to the browser making the request.
@app.route("/")
def index():
    meme = random.choice(MEMES)
    meme_url = url_for("static", filename=meme["file"])
    return render_template("index.html", message=MESSAGE, meme=meme, meme_url=meme_url)

# This starts our Python app
if __name__ == "__main__":
    app.run(debug=True)
