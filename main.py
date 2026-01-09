from flask import Flask

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Olá, Essa é a página Home"

if __name__ == '__main__':
    app.run(debug=True)