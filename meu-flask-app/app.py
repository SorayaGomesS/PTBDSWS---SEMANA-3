from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    nome = request.args.get("nome", "")
    if nome == "Soraya Gomes":
        return "Bem-vinda, Soraya Gomes!"
    else:
        return "Acesso negado!"

if __name__ == "__main__":
    app.run()
