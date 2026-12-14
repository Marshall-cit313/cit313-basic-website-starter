"""Basic Website Exercise - a tiny Flask web server for the files in site/.

You don't need to change this file. Flask serves every file in site/ at the
same path, so site/about.html is http://<your preview>/about.html and
site/css/style.css is /css/style.css.

Next week, in the Bootstrap Project, Flask templates will build the shared
header and footer for you. This week you copy them into every page by hand.
"""
from flask import Flask

# static_folder="site" and static_url_path="" serve site/ at the top of the URL.
app = Flask(__name__, static_folder="site", static_url_path="")


@app.route("/")
def home():
    return app.send_static_file("index.html")


if __name__ == "__main__":
    # Codio serves the preview on port 3000, and the app must listen on 0.0.0.0
    app.run(debug=True, host="0.0.0.0", port=3000)
