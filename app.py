import os
from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "title": "Happy Toys Store",
        "desc": "Christmas toys shopping website with age categories and cart. Built with HTML, CSS and JavaScript.",
        "link": "https://duppalapudikaveri163-alt.github.io/AI-Fundamentalsnotes/"
    },
    {
        "title": "AI Fundamentals Notes",
        "desc": "Notes on AI basics, applications and ethics, hosted on GitHub.",
        "link": "https://github.com/duppalapudikaveri163-alt/AI-Fundamentalsnotes"
    }
]

SKILLS = ["C", "Java", "Python", "SQL", "DBMS", "HTML", "CSS", "JavaScript", "Flask"]


def get_projects():
    db_url = os.environ.get("DATABASE_URL")
    if not db_url:
        return PROJECTS
    try:
        import psycopg2
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS projects (id SERIAL PRIMARY KEY, title TEXT, description TEXT, link TEXT)")
        cur.execute("SELECT COUNT(*) FROM projects")
        if cur.fetchone()[0] == 0:
            for p in PROJECTS:
                cur.execute("INSERT INTO projects (title, description, link) VALUES (%s, %s, %s)", (p["title"], p["desc"], p["link"]))
            conn.commit()
        cur.execute("SELECT title, description, link FROM projects ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [{"title": r[0], "desc": r[1], "link": r[2]} for r in rows]
    except Exception:
        return PROJECTS


@app.route("/")
def home():
    return render_template("index.html", projects=get_projects(), skills=SKILLS)


if __name__ == "__main__":
    app.run(debug=True)
