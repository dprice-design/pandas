from flask import Flask, jsonify
import pandas as pd
app = Flask(__name__)

@app.route('/orders', methods=['GET'])
def get_orders():
    df = pd.read_csv('orders.csv')
    return df.to_json(orient='records')


@app.route('/hello', methods=['GET'])
def hello_world():
    return 'Hello World!'





if __name__ == "__main__":
    app.run(debug=True, port=5000)