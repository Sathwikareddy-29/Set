from flask import Flask, render_template, request
import time

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    list_time = None
    set_time = None

    if request.method == "POST":
        numbers = request.form["numbers"]
        target = int(request.form["target"])

        # Convert input into list
        data = list(map(int, numbers.split()))

        # LIST membership check
        start = time.time()
        target in data
        list_time = time.time() - start

        # SET membership check
        data_set = set(data)
        start = time.time()
        target in data_set
        set_time = time.time() - start

    return render_template(
        "index.html",
        list_time=list_time,
        set_time=set_time
    )

if __name__ == "__main__":
    app.run(debug=True)