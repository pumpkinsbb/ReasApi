import json
from flask import Flask, jsonify, request
from driver import *

app = Flask(__name__)

def write_file(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=2)

def get_dict(filename):
    with open(filename) as file:
        return json.load(file)

@app.route("/save", methods = ["POST"])
def save_body():
    try:
        driver = request.get_json()
        new_driver = Driver.dict_to_class(driver)
        write_file("driver.json", new_driver.to_dict())
        return jsonify({"message":"file saved"})
    except Exception:
        return jsonify({"message": "error"})

@app.route("/renew", methods = ["PATCH"])
def new_body():
    try:
        driver = get_dict("driver.json")
        driver_to_upd = request.get_json()
        for key,item in driver_to_upd.items():
            if key in driver:
                driver[key]=item
        write_file("driver.json", driver)
        return jsonify({"message": "file renewed"})
    except Exception:
        return jsonify({"message": "error"})

@app.route("/return", methods = ["GET"])
def return_body():
    try:
        driver = get_dict("driver.json")
        return jsonify(driver)
    except Exception:
        return jsonify({"message": "error"})

@app.route("/delete", methods = ["DELETE"])
def delete_body():
    try:
        write_file("driver.json",{} )
        return jsonify({"message":"file deleted"})
    except Exception:
        return jsonify({"message": "error"})

if __name__ == "__main__":
    app.run()
