from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

@app.route('/')
def index():
    records = list(collection.find())
    return render_template("index.html", records=records)


client = MongoClient("mongodb+srv://Ashok:Ashokkumar21@cluster0.ptmbo55.mongodb.net/health_tracker?retryWrites=true&w=majority&appName=Cluster0")
db = client["healthTracker"]
collection = db["records"]


@app.route('/submit', methods=["POST"])
def submit():
    water_intake = request.form.get("water_intake")
    sleep = request.form.get("sleep")
    steps = request.form.get("steps")
    name = request.form.get("name")

    # Insert into MongoDB
    collection.insert_one({
        "water_intake": water_intake,
        "sleep": sleep,
        "steps": steps,
        "name": name
    })

    return redirect('/') 

if __name__ == "__main__":
    app.run(debug=True) 
