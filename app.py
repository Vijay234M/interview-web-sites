from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = "your_secret_key"   # change for production

# Dummy database (replace with real DB later)
users = {}

# ------------------ HOME (Index) ------------------
@app.route("/")
def home():
    return render_template("index.html", user=session.get("user"))

# ------------------ REGISTER ------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords do not match!", "error")
            return redirect(url_for("register"))

        if email in users:
            flash("Email already registered!", "error")
            return redirect(url_for("register"))

        # Save user
        users[email] = {
            "first_name": first_name,
            "last_name": last_name,
            "password": password
        }
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")

# ------------------ LOGIN ------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if email not in users or users[email]["password"] != password:
            flash("Invalid email or password!", "error")
            return redirect(url_for("login"))

        # Save user in session
        session["user"] = users[email]["first_name"] + " " + users[email]["last_name"]

        return redirect(url_for("home"))   # send to index.html

    return render_template("login.html")

# ------------------ LOGOUT ------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))

# ------------------ Python Pages ------------------
# ------------------ Python Pages ------------------
@app.route("/python")
def python_page():
    return render_template("python.html")

@app.route("/python2")
def python2_page():
    return render_template("python2.html")

@app.route("/python3")
def python3_page():
    return render_template("python3.html")

@app.route("/python4")
def python4_page():
    return render_template("python4.html")

@app.route("/python5")
def python5_page():
    return render_template("python5.html")

@app.route("/python6")
def python6_page():
    return render_template("python6.html")

@app.route("/python7")
def python7_page():
    return render_template("python7.html")

@app.route("/python8")
def python8_page():
    return render_template("python8.html")

@app.route("/python9")
def python9_page():
    return render_template("python9.html")


# ------------------ Java Pages ------------------
@app.route("/java")
def java_page():
    return render_template("java.html")

@app.route("/java2")
def java2_page():
    return render_template("java2.html")

@app.route("/java3")
def java3_page():
    return render_template("java3.html")

@app.route("/java4")
def java4_page():
    return render_template("java4.html")

@app.route("/java5")
def java5_page():
    return render_template("java5.html")

@app.route("/java6")
def java6_page():
    return render_template("java6.html")

@app.route("/java7")
def java7_page():
    return render_template("java7.html")

# ------------------ HR Pages ------------------
@app.route("/hr")
def hr_page():
    return render_template("hr.html")

@app.route("/hr2")
def hr2_page():
    return render_template("hr2.html")


# ------------------ SQL Placeholder ------------------
# ------------------ SQL Pages ------------------
@app.route("/sql")
def sql_page():
    return render_template("sql.html")

@app.route("/sql2")
def sql2_page():
    return render_template("sql2.html")
  # create sql.html if needed


# ------------------ WebDev ------------------
# ------------------ Web Development Main ------------------
@app.route("/webdev")
def webdev_page():
    return render_template("webdev.html")

# ------------------ HTML Pages ------------------
# ------------------ HTML Pages ------------------
@app.route("/htmlpage", endpoint="htmlpage_page")
def htmlpage():
    return render_template("htmlpage.html")

@app.route("/htmlpage2", endpoint="htmlpage2_page")
def htmlpage2():
    return render_template("htmlpage2.html")

@app.route("/htmlpage3", endpoint="htmlpage3_page")
def htmlpage3():
    return render_template("htmlpage3.html")

@app.route("/htmlpage4", endpoint="htmlpage4_page")
def htmlpage4():
    return render_template("htmlpage4.html")




# ------------------ CSS Pages ------------------
@app.route("/css")
def css_page():
    return render_template("css.html")

@app.route("/css2")
def css2_page():
    return render_template("css2.html")


# ------------------ JavaScript Pages ------------------
@app.route("/javascript")
def javascript_page():
    return render_template("javascript.html")

@app.route("/javascript2")
def javascript2_page():
    return render_template("javascript2.html")


@app.route("/javascript4")
def javascript4_page():
    return render_template("javascript4.html")

@app.route("/javascript5")
def javascript5_page():
    return render_template("javascript5.html")


# ------------------ Test ------------------
@app.route("/test")
def test_page():
    return render_template("test.html")


# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)  