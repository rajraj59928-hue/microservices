from flask import Flask, request, jsonify
from repository.order_repository import create_order, get_orders

app = Flask(__name__)

@app.route('/orders', methods=['POST'])
def add_order():
    data = request.json
    create_order(data['user_id'], data['product'], data['quantity'])
    return jsonify({"message": "Order created"})

@app.route('/orders', methods=['GET'])
def orders():
    return jsonify(get_orders())

if __name__ == '__main__':
    app.run(port=5002)
