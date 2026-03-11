from flask import Flask, render_template
from log_analyzer import analyze_logs

app = Flask(__name__)

@app.route("/")
def dashboard():

    data = analyze_logs()

    return render_template("dashboard.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)