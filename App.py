from flask import Flask, render_template, request

app = Flask(__name__)

numbers = []

@app.route("/", methods=["GET", "POST"])
def home():
    max_n = None
    min_n = None

    if request.method == "POST":
        num = int(request.form["num"])
        numbers.append(num)

    if numbers:
        max_n = max(numbers)
        min_n = min(numbers)

    return render_template("index59.html", numbers=numbers, max_n=max_n, min_n=min_n)

if __name__ == "__main__":
    app.run(debug=True)
