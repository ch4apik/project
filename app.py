from flask import Flask, render_template, request
import requests

app = Flask(__name__)

DEEZER_API_URL = "https://api.deezer.com/search"


@app.route("/", methods=["GET", "POST"])
def index():
    query = ""
    tracks = []

    if request.method == "POST":
        query = request.form.get("query", "").strip()
        if query:
            params = {"q": query}
            try:
                response = requests.get(DEEZER_API_URL, params=params, timeout=5)
                response.raise_for_status()
                data = response.json()
                tracks = data.get("data", [])
            except Exception as e:
                print("Ошибка при запросе к Deezer:", e)

    return render_template("index.html", query=query, tracks=tracks)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
