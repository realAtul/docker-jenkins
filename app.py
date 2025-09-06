from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Atul, this is HTTP running inside Docker!"

@app.route("/hello/<name>")
def hello(name):
    return f"Hi {name}, welcome to HTTP + Docker + Kubernetes!"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.form
    return f"You submitted: {data}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

