from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "<h1>Hello CI/CD - version 1</h1>"


if __name__ == "__main__":
    app.run(debug=True)
