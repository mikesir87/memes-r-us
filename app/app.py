import random
from flask import Flask, render_template, url_for

app = Flask(__name__)

# Each entry is a caption plus either:
#   "file": a meme in app/static/memes/ (the Docker-branded SVG memes), or
#   "id":   the Giphy media ID of a gif on giphy.com. To add one, find a gif,
#           copy the ID from its URL (https://giphy.com/gifs/...-<ID>) and
#           add a line here.
MEMES = [
    {"file": "latest-tag.svg", "caption": "Pinning tags is for the weak"},
    {"file": "works-on-my-machine.svg", "caption": "Then we'll ship your machine"},
    {"file": "image-size.svg", "caption": "Multi-stage builds: chef's kiss"},
    {"file": "prune.svg", "caption": "Captain, where's the data?"},
    {"file": "crashloop.svg", "caption": "restarts: 4,812. This is fine."},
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


def meme_url(meme):
    if "file" in meme:
        return url_for("static", filename=f"memes/{meme['file']}")
    return f"https://media.giphy.com/media/{meme['id']}/giphy.gif"


# This function will be run whenever requests to "/" are made by the browser.
# The HTML returned from here will be sent to the browser making the request.
@app.route("/")
def index():
    meme = random.choice(MEMES)
    return render_template(
        "index.html",
        message=random.choice(GREETINGS),
        caption=meme["caption"],
        meme_url=meme_url(meme),
    )


# This starts our Python app
if __name__ == "__main__":
    app.run(debug=True)
