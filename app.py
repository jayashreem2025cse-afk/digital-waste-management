from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["digital_waste_db"]
collection = db["complaints"]

@app.route("/")
def home():
    complaints = list(collection.find())
    return render_template("index.html", complaints=complaints)

@app.route("/add", methods=["POST"])
def add_complaint():
    location = request.form["location"]
    description = request.form["description"]

    complaint = {
        "location": location,
        "description": description,
        "status": "Pending"
    }

    collection.insert_one(complaint)
    return redirect("/")
    
@app.route("/delete/<id>")
def delete_complaint(id):
    from bson.objectid import ObjectId
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)