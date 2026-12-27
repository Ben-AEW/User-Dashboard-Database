from flask import Flask, render_template, url_for, request, redirect
import sqlite3 as sq

app = Flask(__name__)

@app.route("/")
def loginPage():       
    
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        return redirect(url_for("dashboard"))
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port="5001")
