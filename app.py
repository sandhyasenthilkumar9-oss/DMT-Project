from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_news():

    news = request.form["news"]

    # Temporary result
    result = "FAKE NEWS"
    confidence = 85

    return render_template(
        "index.html",
        news=news,
        result=result,
        confidence=confidence
    )

if __name__ == "__main__":
    app.run(debug=True)