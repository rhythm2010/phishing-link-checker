from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    result_class = None

    if request.method == "POST":
        url = request.form["url"]

        # Demo logic (replace with ML model)
        if "login" in url or "bank" in url or "verify" in url:
            result = "⚠️ Phishing Website Detected"
            result_class = "phishing"
        else:
            result = "✅ Legitimate Website"
            result_class = "safe"

    return render_template("index.html", result=result, result_class=result_class)

if __name__ == "__main__":
    app.run(debug=True)

