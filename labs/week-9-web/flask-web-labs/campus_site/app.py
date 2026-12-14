"""Labs 3.2 to 3.6: a small multi-page web site for a department's course catalog.

  /                 home page                          (Lab 3.2: templates and a shared layout)
  /courses          all courses, from a Python list    (Lab 3.3: Jinja2 loops)
  /courses/<code>   one course, or a friendly 404      (Lab 3.3: dynamic URLs)
  /contact          a form with server-side checks     (Lab 3.4: GET and POST)
  /visitor          what the server knows about you    (Lab 3.6: other computers visit)

Run:  python app.py                  (only this computer)
      python app.py --lan            (Lab 3.6: phones and laptops on your network too)
Then open http://127.0.0.1:5000/
"""
import sys
from datetime import datetime

from flask import Flask, abort, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "change-me"          # needed by flash(); any random text in a real site

# The site's "database" for now: a list of dicts. The REST topic moves this into SQLite.
COURSES = [
    {"code": "CS661", "title": "Python Programming", "credits": 3,
     "topics": ["Python for Java programmers", "networking", "web apps", "machine learning"]},
    {"code": "CS612", "title": "Concepts and Structures in Internet Computing", "credits": 3,
     "topics": ["HTTP", "web services", "REST and JSON", "cloud deployment"]},
    {"code": "CS627", "title": "Artificial Intelligence", "credits": 3,
     "topics": ["search", "knowledge representation", "machine learning"]},
]
MESSAGES = []                         # contact-form messages received since the server started


def find_course(code):
    return next((c for c in COURSES if c["code"].lower() == code.lower()), None)


@app.route("/")
def home():
    return render_template("index.html", course_count=len(COURSES), now=datetime.now())


@app.route("/courses")
def courses():
    topic = request.args.get("topic", "").strip().lower()      # /courses?topic=web
    shown = [c for c in COURSES if not topic or any(topic in t for t in c["topics"])]
    return render_template("courses.html", courses=shown, topic=topic)


@app.route("/courses/<code>")
def course_detail(code):
    course = find_course(code)
    if course is None:
        abort(404)                    # Flask answers with our 404.html page below
    return render_template("course.html", course=course)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = {"name": "", "email": "", "message": ""}
    errors = {}
    if request.method == "POST":
        form = {key: request.form.get(key, "").strip() for key in form}
        if not form["name"]:
            errors["name"] = "Please tell us your name."
        if "@" not in form["email"] or "." not in form["email"].split("@")[-1]:
            errors["email"] = "Please enter a valid email address."
        if len(form["message"]) < 10:
            errors["message"] = "The message must be at least 10 characters long."
        if not errors:
            MESSAGES.append(dict(form, received=datetime.now().strftime("%H:%M:%S")))
            flash(f"Thank you, {form['name']}! Your message was received.")
            return redirect(url_for("contact"))      # Post/Redirect/Get: reload is safe
    return render_template("contact.html", form=form, errors=errors, count=len(MESSAGES))


@app.route("/visitor")
def visitor():
    return render_template("visitor.html", ip=request.remote_addr,
                           agent=request.headers.get("User-Agent", "unknown"),
                           host=request.host)


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html", path=request.path), 404


if __name__ == "__main__":
    if "--lan" in sys.argv:
        # 0.0.0.0 = listen on every network adapter, so other computers can connect.
        app.run(host="0.0.0.0", port=5000, debug=False)
    else:
        app.run(debug=True)
