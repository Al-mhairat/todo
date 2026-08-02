from flask import Flask, render_template, request, redirect
from sqlalchemy import insert, select

from app.db import engine
from app.models import metadata, todos

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# Create tables
metadata.create_all(engine)


@app.route("/")
def home():
    with engine.connect() as conn:
        todos_list = conn.execute(
            select(todos)
        ).mappings().all()

    return render_template("index.html", todos=todos_list)


@app.route("/add", methods=["POST"])
def add_todo():
    title = request.form["title"]

    with engine.begin() as conn:
        conn.execute(
            insert(todos).values(
                title=title,
                completed=0
            )
        )

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)