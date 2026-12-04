import random
from flask import Flask, render_template, url_for
app = Flask(__name__)

# The custom message shown at the top of the page
MESSAGE = "The spice must flow. The groove must swing. The ball must go through the hoop."

# Our three memes (Dune x Boston Celtics x jazz). One is chosen at random on each page load.
MEMES = [
    {
        "file": "memes/rebound-universe.svg",
        "alt": "A sandworm rises over a dune next to a basketball hoop: He who controls the rebound controls the universe.",
    },
    {
        "file": "memes/litany-against-foul-trouble.svg",
        "alt": "The Litany Against Foul Trouble, in the style of Dune's Litany Against Fear.",
    },
    {
        "file": "memes/kind-of-green.svg",
        "alt": "Album cover parody: Kind of Green by the Miles Atreides Quintet.",
    },
]

# This function will be run whenever requests to "/" are made by the browser.
# The HTML returned from here will be sent to the browser making the request.
@app.route("/")
def index():
    meme = random.choice(MEMES)
    meme_url = url_for("static", filename=meme["file"])
    return render_template("index.html", message=MESSAGE, meme_url=meme_url, meme_alt=meme["alt"])

# This starts our Python app
if __name__ == "__main__":
    app.run(debug=True)
