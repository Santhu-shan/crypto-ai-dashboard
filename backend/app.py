from flask import Flask, jsonify, request
from flask_cors import CORS
from services.crypto_api import get_prices, get_candles
from services.predictor import predict_price
from services.sentiment import get_sentiment
from services.portfolio import add_asset, get_portfolio

app = Flask(__name__)
CORS(app)

@app.route("/api/prices")
def prices():

    prices = get_prices()
    prediction = predict_price(prices)

    return jsonify({
        "history": prices,
        "prediction": prediction
    })


@app.route("/api/candles")
def candles():
    return jsonify(get_candles())


@app.route("/api/news")
def news():
    return jsonify(get_sentiment())


@app.route("/api/portfolio", methods=["GET","POST"])
def portfolio():

    if request.method == "POST":

        data=request.json
        add_asset(data["symbol"],data["amount"],data["price"])
        return {"status":"added"}

    return jsonify(get_portfolio())


if __name__ == "__main__":
    app.run(debug=True)