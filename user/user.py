from flask import Flask, request, jsonify, make_response
import json
import time

app = Flask(__name__)

PORT = 3203
HOST = '0.0.0.0'

with open('{}/databases/users.json'.format("."), "r") as jsf:
   users = json.load(jsf)["users"]

def write(users):
    with open('{}/databases/users.json'.format("."), 'w') as f:
        full = {}
        full['users']=users
        json.dump(full, f)

def timestamp():
    return int(time.time())

@app.route("/users", methods=['GET'])
def listUsers():
   return make_response(jsonify(users))

@app.route("/users/<userId>", methods=['GET'])
def getUser(userId):
    for user in users:
        if str(user["id"]) == str(userId):
            return make_response(jsonify(user),200)
    return make_response(jsonify({"error":"User ID not found"}), 500)

@app.route("/users/<userId>", methods=['POST'])
def createUser(userId):
    req = request.get_json()
    for user in users:
        if str(user["id"]) == str(userId):
            return make_response(jsonify({"error": "User ID already exists"}), 500)
    req["last_active"] = timestamp()
    users.append(req)
    write(users)
    return make_response(jsonify({"message":"User added"}),200)

@app.route("/users/<userId>/admin", methods=['GET'])
def isUserAdmin(userId):
    for user in users:
        if str(user["id"]) == str(userId):
            if user["is_admin"]:
                return make_response(jsonify(user),200)
            else:
                return make_response(jsonify({"error": "Access forbidden"}), 500)
    return make_response(jsonify({"error":"User ID not found"}), 500)

@app.route("/users/<userId>/last-active", methods=['PUT'])
def updateLastActive(userId):
    for user in users:
        if str(user["id"]) == str(userId):
            user["last_active"] = timestamp()
            write(users)
            return make_response(jsonify(user),200)
    return make_response(jsonify({"error":"User ID not found"}),500)

@app.route("/users/<userId>/name/<name>", methods=['PUT'])
def updateName(userId, name):
    for user in users:
        if str(user["id"]) == str(userId):
            user["name"] = str(name)
            user["last_active"] = timestamp()
            write(users)
            return make_response(jsonify(user),200)
    return make_response(jsonify({"error":"User ID not found"}),500)

@app.route("/users/<userId>", methods=['DELETE'])
def deleteUser(userId):
    for user in users:
        if str(user["id"]) == str(userId):
            users.remove(user)
            write(users)
            return make_response(jsonify(user),200)
    return make_response(jsonify({"error":"User ID not found"}), 500)

if __name__ == "__main__":
   print("Server running in port %s"%(PORT))
   app.run(host=HOST, port=PORT)
