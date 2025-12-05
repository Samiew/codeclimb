from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html", title="CodeClimb | Growth Journey")

@app.route("/basecamp")
def basecamp():
    return render_template("basecamp.html", title="CodeClimb | Base Camp")

if __name__ == "__main__":
    app.run(debug=True)
