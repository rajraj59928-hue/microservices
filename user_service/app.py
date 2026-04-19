from flask import Flask, request, jsonify
from repository.user_repository import create_user, get_users

app = Flask(__name__)

@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    create_user(data['name'], data['email'])
    return jsonify({"message": "User created"})

@app.route('/users', methods=['GET'])
def users():
    return jsonify(get_users())

if __name__ == '__main__':
    app.run(port=5001)
