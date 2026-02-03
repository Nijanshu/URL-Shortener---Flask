from flask import Flask, render_template, request, redirect, url_for
import string
import random
from urllib.parse import urlparse



app = Flask(__name__)

# store URLs (for learning purpose)
url_map = {}

# generate random short code
def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def is_valid_url(url):
    parsed = urlparse(url)
    return bool(parsed.scheme and parsed.netloc)


@app.route("/", methods=["GET", "POST"])
def home():
    short_url = None
    error = None

    if request.method == "POST":
        long_url = request.form["long_url"]

        if not is_valid_url(long_url):
            error = "Please enter a valid URL (include http:// or https://)"
        else:
            short_code = generate_short_code()
            url_map[short_code] = long_url
            short_url = request.host_url + short_code

    return render_template("index.html", short_url=short_url, error=error)


@app.route("/<short_code>")
def redirect_url(short_code):
    long_url = url_map.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found", 404


if __name__ == "__main__":
    app.run(debug=True)
