from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def info():
    return jsonify({
        "nombre": "Jackeline Carías",
        "album_favorito": "Un verano sin ti"
    })

if __name__ == "__main__":
    app.run(debug=True)
