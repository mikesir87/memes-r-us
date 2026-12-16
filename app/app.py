import random
from flask import Flask, render_template, request

app = Flask(__name__)

# Memes pulled from giphy.com. Each entry is the Giphy media ID plus a caption.
# To add one, find a gif on giphy.com, copy the ID from its URL
# (https://giphy.com/gifs/...-<ID>) and add a line here.
MEMES = [
    {"id": "9t9WIiEDUWxiYRWDBz", "caption": "The sentence that launched a thousand Dockerfiles"},
    {"id": "oQOCvpEdSWdORgY7wi", "caption": "The problem containers were invented to solve"},
    {"id": "cUMNWzWZ5n75LvcCIe", "caption": "Containers, as the Captains see them"},
    {"id": "Hw8vYF4DNRCKY", "caption": "docker push, but make it dramatic"},
    {"id": "PApUm1HPVYlDNLoMmr", "caption": "Deploying straight to prod. What could go wrong?"},
    {"id": "XHxBu4bStsmRYeVgnP", "caption": "docker ps: 0 healthy containers"},
    {"id": "GNNwrch6eoXuTs2uLo", "caption": "Every container in the cluster: CrashLoopBackOff"},
    {"id": "tZyxxR4lUIRnTgIzl9", "caption": "Our CI pipeline, still shipping somehow"},
    {"id": "gDllSSJi9Knew", "caption": "Captain, after tagging :latest in production"},
    {"id": "3oEjHKjVoNVsCeMoDe", "caption": "It's Friday! Time to deploy!"},
    {"id": "FspLvJQlQACXu", "caption": "Have you tried restarting the container?"},
    {"id": "14hs7g86sQqDF6", "caption": "Reviewing a Dockerfile with 40 RUN layers"},
    {"id": "kyLYXonQYYfwYDIeZl", "caption": "docker compose up worked on the first try"},
    {"id": "IwAZ6dvvvaTtdI8SD5", "caption": "The build is green!"},
]

GREETINGS = [
    "Welcome, Docker Captains! 🐳",
    "Ahoy, Captains! ⚓",
    "All hands on deck! 🚢",
    "Permission to come aboard? 🐳",
]


def giphy_url(meme_id):
    return f"https://media.giphy.com/media/{meme_id}/giphy.gif"


# This function will be run whenever requests to "/" are made by the browser.
# The HTML returned from here will be sent to the browser making the request.
@app.route("/")
def index():
    meme = random.choice(MEMES)
    return render_template(
        "index.html",
        message=random.choice(GREETINGS),
        caption=meme["caption"],
        meme_url=giphy_url(meme["id"]),
    )


# This starts our Python app
if __name__ == "__main__":
    app.run(debug=True)
