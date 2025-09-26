from flask import Flask, render_template, request, jsonify, make_response
import requests
import json
from werkzeug.exceptions import NotFound

app = Flask(__name__)

PORT = 3201
HOST = '0.0.0.0'

with open('{}/databases/bookings.json'.format("."), "r") as jsf:
   bookings = json.load(jsf)["bookings"]

def write(bookings):
    with open('{}/databases/bookings.json'.format("."), 'w') as f:
        full = {}
        full['bookings']=bookings
        json.dump(full, f)

@app.route("/bookings", methods=['GET'])
def listBookings():
    return make_response(jsonify(bookings))

@app.route("/bookings/dates/<date>/users/<userId>", methods=['GET'])
def getBooking(date,userId):
    for booking in bookings:
        if str(booking["userid"]) == str(userId):
            for _date in booking["dates"]:
                if str(_date["date"]) == str(date):
                    return make_response(jsonify(_date))
    return make_response(jsonify({"error":"Booking not found"}), 500)
@app.route("/bookings/users/<userId>", methods=['GET'])
def getBookingByUser(userId):
    for booking in bookings:
        if str(booking["userid"]) == str(userId):
            return make_response(jsonify(booking["dates"]))
    return make_response(jsonify({"error":"Booking not found"}), 500)

@app.route("/bookings", methods=['POST'])
def addBooking():
    req=request.get_json()
    response = requests.get("http://localhost:3203/users/{}".format(req["userId"]))
    if response.status_code != 200:
        return make_response(jsonify({"error": "User not found"}), 500)
    response = requests.get("http://localhost:3202/schedules/{}".format(req["date"]))
    if response.status_code != 200 or str(req["movieId"]) not in response.json().get("movies"):
        return make_response(jsonify({"error": "Schedule not found"}), 500)
    for booking in bookings:
        if str(booking["userid"]) == str(req["userId"]):
            for date in booking["dates"]:
                if str(date["date"]) == str(req["date"]):
                    for movieId in date["movies"]:
                        if str(movieId) == str(req["movieId"]):
                            return make_response(jsonify({"error":"Booking already exists"}), 500)
                    date["movies"].append(str(req["movieId"]))
                    write(bookings)
                    return make_response(jsonify({"message": "Booking added"}), 200)
            date = {}
            date["date"] = str(req["date"])
            date["movies"] = [str(req["movieId"])]
            booking["dates"].append(date)
            write(bookings)
            return make_response(jsonify({"message": "Booking added"}), 200)
    booking = {}
    booking["userid"] = str(req["userId"])
    date = {}
    date["date"] = str(req["date"])
    date["movies"] = [str(req["movieId"])]
    booking["dates"] = [date]
    bookings.append(booking)
    write(bookings)
    return make_response(jsonify({"message":"Schedule added"}), 200)

@app.route("/bookings", methods=['DELETE'])
def deleteBooking():
    req = request.get_json()
    userId = req.get("userId")
    date = req.get("date")
    movieId = req.get("movieId")
    for booking in bookings:
        if str(booking["userid"]) == str(userId):
            for _date in booking["dates"]:
                if str(_date["date"]) == str(date):
                    if movieId in _date["movies"]:
                        _date["movies"].remove(movieId)
                        if not _date["movies"]:
                            booking["dates"].remove(_date)
                        if not booking["dates"]:
                            bookings.remove(booking)
                        write(bookings)
                        return make_response(jsonify({"message": "Booking deleted"}), 200)
                    else:
                        return make_response(jsonify({"error": "Movie not found"}), 500)
    return make_response(jsonify({"error": "Booking not found"}), 500)

if __name__ == "__main__":
   print("Server running in port %s"%(PORT))
   app.run(host=HOST, port=PORT)
