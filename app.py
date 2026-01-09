from flask import Flask, render_template, request, jsonify
import secrets
from api.orderpay import orderandpay
from api.payout import payment
from config.config import MERCHANTS, PAYOUT_CONFIGURATIONS

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

#页面路由
@app.route('/')
def index():
    return render_template('contact.html', merchants=MERCHANTS)


@app.route('/contact')
def contact():
    return render_template('contact.html', merchants=MERCHANTS)


@app.route('/payout')
def payout():
    for config in PAYOUT_CONFIGURATIONS:
        merchant_id = config['merchant_id']
        merchant = MERCHANTS.get(merchant_id)
        if merchant:
            config['merchant'] = merchant
    return render_template('payout.html', payout_configs=PAYOUT_CONFIGURATIONS)


# API路由
@app.route('/api/orderpay', methods=['POST'])
def create_order():
    return jsonify(orderandpay(request.json))


@app.route('/api/payout', methods=['POST'])
def create_payout():

    return jsonify(payment(request.json))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)