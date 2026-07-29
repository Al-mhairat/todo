from flask import Flask, render_template
from app.db import engine
from app.models import metadata

app = Flask(__name__)

metadata.create_all(engine)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)