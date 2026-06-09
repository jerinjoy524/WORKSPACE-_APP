from flask import Flask, render_template

app = Flask(__name__)

workers = [
    {"id": 1, "name": "Sreeja Rajan", "category": "Maid", "experience": 7, "hourly_rate": 120, "rating": 4.9},
    {"id": 2, "name": "Priya Menon", "category": "Maid", "experience": 4, "hourly_rate": 100, "rating": 4.7}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/workers")
def worker_list():
    return render_template("workers.html", workers=workers)

@app.route("/worker/<int:worker_id>")
def worker_profile(worker_id):
    worker = next((w for w in workers if w["id"] == worker_id), None)
    return render_template("worker_profile.html", worker=worker)

if __name__ == "__main__":
    app.run(debug=True)
