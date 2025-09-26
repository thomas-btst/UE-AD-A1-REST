from flask import Flask, render_template, request, jsonify, make_response
import json
import requests
from werkzeug.exceptions import NotFound

app = Flask(__name__)

PORT = 3202
HOST = '0.0.0.0'

with open('{}/databases/times.json'.format("."), "r") as jsf:
   schedule = json.load(jsf)["schedule"]

def write(schedule):
    with open('{}/databases/times.json'.format("."), "w") as f:
        full={}
        full["schedule"]=schedule
        json.dump(full,f)
        
@app.route("/schedules", methods=['GET'])
def listSchedule():
    return make_response(jsonify(schedule))

@app.route("/schedules/<date>", methods=['GET'])
def getSchedule(date):
    for entry in schedule:
        if str(entry["date"]) == str(date):
            return make_response(jsonify(entry),200)
    return make_response(jsonify({"error": "date not found"}),500)

@app.route("/schedules/<date>/users/<userId>", methods=['POST'])
def addSchedule(date, userId):
    req = request.get_json()

    response = requests.get("http://localhost:3203/users/{}/admin".format(userId))
    if response.status_code != 200:
        return make_response(jsonify({"error": "Access forbidden"}), 500)

    for movieId in req["movies"]:
        response = requests.get("http://localhost:3200/movies/{}".format(movieId))
        if response.status_code != 200:
            return make_response(jsonify({"error": "Movie not found"}), 500)
    for entry in schedule:
        if str(entry["date"]) == str(date):
            return make_response(jsonify({"error": "date already exists"}), 500)
    schedule.append(req)
    write(schedule)
    return make_response(jsonify({"message":"Schedule added"}), 200)

@app.route("/schedules/<date>/users/<userId>", methods=['DELETE'])
def deleteSchedule(date, userId):

    response = requests.get("http://localhost:3203/users/{}/admin".format(userId))
    if response.status_code != 200:
        return make_response(jsonify({"error": "Access forbidden"}), 500)

    for entry in schedule:
        if str(entry["date"]) == str(date):
            schedule.remove(entry)
            write(schedule)
            return make_response(jsonify(entry), 200)
    return make_response(jsonify({"error": "date not found"}), 500)


if __name__ == "__main__":
   print("Server running in port %s"%(PORT))
   app.run(host=HOST, port=PORT)
