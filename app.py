from flask import Flask, render_template, request, redirect, url_for
import string
import random

app = Flask(__name__)

# store URLs (for learning purpose)
url_map = {}

# generate random short code
def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


@app.route("/", methods=["GET", "POST"])
def home():
    short_url = None
    if request.method == "POST":
        long_url = request.form["long_url"]
        short_code = generate_short_code()
        url_map[short_code] = long_url
        short_url = request.host_url + short_code

    return render_template("index.html", short_url=short_url)


@app.route("/<short_code>")
def redirect_url(short_code):
    long_url = url_map.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found", 404


if __name__ == "__main__":
    app.run(debug=True)
