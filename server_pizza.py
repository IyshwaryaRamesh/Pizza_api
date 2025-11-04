from flask import Flask, request, jsonify

app = Flask(__name__)
@app.route('/order', methods=['POST'])
def order_pizza():
    data = request.get_json()
    toppings = data.get('toppings', [])
    message = f"Okay, your order for a pizza with {', '.join(toppings)} is accepted!"
    return jsonify({'message': message})

@app.route('/customer_order', methods=['POST'])
def customer_order():
    user_text = request.data.decode('utf-8')  
    message = f"Your custom order '{user_text}' was received and is being prepared!"
    return message 

if __name__ == '__main__':
    app.run(debug=True)
