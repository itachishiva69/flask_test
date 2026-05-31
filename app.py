from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Wellcome to Home Page"


@app.route("/admin")
def admin():
    return "Wellcome to Admin Page"








if __name__ == "__main__":
    app.run(debug=True)