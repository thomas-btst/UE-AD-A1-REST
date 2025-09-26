from flask import Flask, request, jsonify, make_response
import json
import sys
from werkzeug.exceptions import NotFound
import requests

app = Flask(__name__)

PORT = 3200
HOST = '0.0.0.0'

with open('{}/databases/movies.json'.format("."), 'r') as jsf:
    movies = json.load(jsf)["movies"]
    print(movies)

def write(movies):
    with open('{}/databases/movies.json'.format("."), 'w') as f:
        full = {}
        full['movies']=movies
        json.dump(full, f)

# root message
@app.route("/movies", methods=['GET'])
def listMovies():
    return make_response(jsonify(movies))

@app.route("/movies/<movieId>", methods=['GET'])
def getMovie(movieId):
    for movie in movies:
        if str(movie["id"]) == str(movieId):
            return make_response(jsonify(movie),200)
    return make_response(jsonify({"error":"Movie ID not found"}), 500)

@app.route("/movies/<movieId>/users/<userId>", methods=['POST'])
def addMovie(movieId, userId):
    req = request.get_json()

    response = requests.get("http://localhost:3203/users/{}/admin".format(userId))
    if response.status_code != 200:
        return make_response(jsonify({"error": "Access forbidden"}), 500)

    for movie in movies:
        if str(movie["id"]) == str(movieId):
            return make_response(jsonify({"error": "movie ID already exists"}), 500)
    movies.append(req)
    write(movies)
    return make_response(jsonify({"message":"movie added"}),200)

@app.route("/movies/<movieId>/<rate>/users/<userId>", methods=['PUT'])
def updateMovieRate(movieId, rate, userId):

    response = requests.get("http://localhost:3203/users/{}/admin".format(userId))
    if response.status_code != 200:
        return make_response(jsonify({"error": "Access forbidden"}), 500)

    for movie in movies:
        if str(movie["id"]) == str(movieId):
            movie["rating"] = int(rate)
            write(movies)
            return make_response(jsonify(movie),200)
    return make_response(jsonify({"error":"movie ID not found"}),500)

@app.route("/movies/<movieId>/users/<userId>", methods=['DELETE'])
def deleteMovie(movieId, userId):

    response = requests.get("http://localhost:3203/users/{}/admin".format(userId))
    if response.status_code != 200:
        return make_response(jsonify({"error": "Access forbidden"}), 500)

    for movie in movies:
        if str(movie["id"]) == str(movieId):
            movies.remove(movie)
            write(movies)
            return make_response(jsonify(movie),200)
    return make_response(jsonify({"error":"movie ID not found"}), 500)

if __name__ == "__main__":
    #p = sys.argv[1]
    print("Server running in port %s"%(PORT))
    app.run(host=HOST, port=PORT)
