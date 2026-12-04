from datetime import date
from flask import Flask, render_template

# Flask looks for templates in a folder called "templates" by default.
# Yours are in "frontend", so tell Flask where to look.
# (If this file sits in a different folder from "frontend", adjust the path, e.g. "../frontend".)
app = Flask(__name__, template_folder="../../frontend/templates")


# ---- Fake data (stand-in until the database exists) ----
FAKE_ANNOUNCEMENTS = [
    {"id": 1, "title": "Fall Parent-Teacher Conferences", "author": "Pigeon Academy Office",
     "source": "school", "event_date": "2026-11-05", "posted": "2026-10-20",
     "attachments": [{"name": "schedule.pdf"}]},
    {"id": 2, "title": "6th Grade Science Fair Project Guidelines", "author": "Mr. Daniel Rivera",
     "source": "teacher", "event_date": "2026-11-12", "posted": "2026-10-19",
     "attachments": [{"name": "rubric.pdf"}, {"name": "example.jpg"}]},
    {"id": 3, "title": "Picture Day", "author": "Pigeon Academy Office",
     "source": "school", "event_date": "2026-10-29", "posted": "2026-10-18",
     "attachments": [{"name": "order-form.pdf"}, {"name": "backdrop.jpg"}]},
    {"id": 4, "title": "Field Trip to the Riverside Nature Center", "author": "Mr. Daniel Rivera",
     "source": "teacher", "event_date": "2026-10-30", "posted": "2026-10-17",
     "attachments": [{"name": "permission-slip.pdf"}, {"name": "map.jpg"}]},
    {"id": 5, "title": "Early Dismissal for Staff Development", "author": "Pigeon Academy Office",
     "source": "school", "event_date": "2026-11-06", "posted": "2026-10-16",
     "attachments": []},
]

# ---- Custom Jinja filter: "2026-11-05" -> "Nov 5, 2026" ----
@app.template_filter("fmt_date")
def fmt_date(value):
    d = date.fromisoformat(value) if isinstance(value, str) else value
    return f"{d:%b} {d.day}, {d.year}"

# ---- The page route ----
@app.route("/announcements")
def view_announcements():
    role = "parent"      # TODO: get from the logged-in user
    read_ids = {4, 5}    # TODO: get from your data layer

    items = FAKE_ANNOUNCEMENTS
    if role == "admin":
        items = [a for a in items if a["source"] == "school"]
    items = sorted(items, key=lambda a: (a["posted"], a["id"]), reverse=True)[:5]

    return render_template("viewAnnouncements.html",
                           role=role, read_ids=read_ids, announcements=items)

if __name__ == "__main__":
    app.run(debug=True, port=5001)