from flask import Flask, render_template, request, jsonify
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Merchant configurations
MERCHANTS = [
    {
        "id": "merchant-1",
        "name": "商户一 (生产环境)",
        "appId": "68f1bc23a9374001819",
        "merchantKey": "MIIEvQIBADANBgkq",
        "environment": "online",
    },
    {
        "id": "merchant-2",
        "name": "商户二 (测试环境)",
        "appId": "test123456789",
        "merchantKey": "TestKeyABCDEF123",
        "environment": "sandbox",
    },
    {
        "id": "merchant-3",
        "name": "商户三 (开发环境)",
        "appId": "dev987654321",
        "merchantKey": "DevKeyXYZ789",
        "environment": "test",
    },
]

# Payout configurations
PAYOUT_CONFIGURATIONS = [
    {
        "id": "config-1",
        "name": "俄罗斯 - 银行转账配置 (个人)",
        "merchant": {
            "name": "商户一 (生产环境)",
            "environment": "online",
            "appId": "68f1bc23a9374001819",
            "merchantKey": "MIIEvQIBADANBgkq",
        },
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "BankTransfer",
            "paymentMethodName": "银行转账",
            "paymentType": "BANK_TRANSFER",
            "tradeCurrency": "RUB",
            "fields": {
                "payeeAccountNo": "12345678901234567890",
                "payeeName": "Ivanov, Ivan",
                "firstName": "Ivan",
                "middleName": "Ivanovich",
                "lastName": "Ivanov",
                "payeePhone": "79123456789",
                "payeeDocumentId": "123456789012",
                "bankCode": "044525225",
                "remark": "Payment for services according to contract 123 from 01.02.2024 to Ivanov Ivan",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-2",
        "name": "俄罗斯 - 企业银行转账配置",
        "merchant": {
            "name": "商户二 (沙箱环境)",
            "environment": "sandbox",
            "appId": "test123456789",
            "merchantKey": "TestKeyABCDEF123",
        },
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "BankTransfer_2B",
            "paymentMethodName": "企业银行转账",
            "paymentType": "BANK_TRANSFER_2B",
            "tradeCurrency": "RUB",
            "fields": {
                "payeeAccountNo": "12345678901234567890",
                "payeeName": "OOO TechCompany",
                "payeeDocumentType": "123456789",
                "payeeDocumentId": "1234567890",
                "bankCode": "044525225",
                "remark": "Payment for IT services contract 456",
                "payeeType": "CORPORATION",
                "purpose": "SERVICE",
            },
        },
    },
    {
        "id": "config-3",
        "name": "俄罗斯 - SBP快速支付配置",
        "merchant": {
            "name": "商户一 (生产环境)",
            "environment": "online",
            "appId": "68f1bc23a9374001819",
            "merchantKey": "MIIEvQIBADANBgkq",
        },
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "SBP",
            "paymentMethodName": "快速支付系统",
            "paymentType": "REALTIME_PAYMENT",
            "tradeCurrency": "RUB",
            "fields": {
                "payeePhone": "71234567890",
                "targetOrg": "SBERBANK",
                "remark": "Payment for goods contract 789",
                "purpose": "GOODS",
            },
        },
    },
    {
        "id": "config-4",
        "name": "哈萨克斯坦 - 银行卡配置",
        "merchant": {
            "name": "商户三 (测试环境)",
            "environment": "test",
            "appId": "dev987654321",
            "merchantKey": "",
        },
        "payout": {
            "country": "KZ",
            "countryName": "哈萨克斯坦",
            "paymentMethod": "CARD",
            "paymentMethodName": "银行卡",
            "paymentType": "CARD",
            "tradeCurrency": "KZT",
            "fields": {
                "payeeAccountNo": "1234567890123456",
                "payeeName": "Nurlan Kazakov",
                "firstName": "Nurlan",
                "lastName": "Kazakov",
                "payeePhone": "77012345678",
                "targetOrg": "KASPI",
                "remark": "Gaming rewards payment",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-5",
        "name": "印尼 - DANA钱包配置",
        "merchant": {
            "name": "商户二 (沙箱环境)",
            "environment": "sandbox",
            "appId": "test123456789",
            "merchantKey": "TestKeyABCDEF123",
        },
        "payout": {
            "country": "ID",
            "countryName": "印度尼西亚",
            "paymentMethod": "DANA",
            "paymentMethodName": "DANA钱包",
            "paymentType": "WALLET",
            "tradeCurrency": "IDR",
            "fields": {
                "payeeAccountNo": "081234567890",
                "payeeName": "Ahmad Suryadi",
                "firstName": "Ahmad",
                "lastName": "Suryadi",
                "targetOrg": "DANA",
                "remark": "Gaming payout",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-6",
        "name": "印尼 - 银行转账配置",
        "merchant": {
            "name": "商户一 (生产环境)",
            "environment": "online",
            "appId": "68f1bc23a9374001819",
            "merchantKey": "MIIEvQIBADANBgkq",
        },
        "payout": {
            "country": "ID",
            "countryName": "印度尼西亚",
            "paymentMethod": "BankTransfer",
            "paymentMethodName": "银行转账",
            "paymentType": "BANK_TRANSFER",
            "tradeCurrency": "IDR",
            "fields": {
                "payeeAccountNo": "1234567890",
                "payeeName": "Budi Santoso",
                "firstName": "Budi",
                "lastName": "Santoso",
                "payeePhone": "081234567890",
                "targetOrg": "BCA",
                "remark": "Service payment",
                "purpose": "SERVICE",
            },
        },
    },
]


@app.route('/')
def index():
    return render_template('contact.html', merchants=MERCHANTS)


@app.route('/contact')
def contact():
    return render_template('contact.html', merchants=MERCHANTS)


@app.route('/payout')
def payout():
    return render_template('payout.html', payout_configs=PAYOUT_CONFIGURATIONS)


@app.route('/api/create-order', methods=['POST'])
def create_order():
    data = request.json
    # Mock order creation logic
    response = {
        'success': True,
        'message': '订单创建成功',
        'orderId': 'ORD-2024-001',
        'status': '待支付',
        'paymentLink': 'https://payment.example.com/checkout?order=ORD-2024-001'
    }
    return jsonify(response)


@app.route('/api/create-payout', methods=['POST'])
def create_payout():
    data = request.json
    config_id = data.get('configId')
    order_id = data.get('orderId')
    trade_amount = data.get('tradeAmount')
    
    config = next((c for c in PAYOUT_CONFIGURATIONS if c['id'] == config_id), None)
    
    if not config:
        return jsonify({'success': False, 'message': '请先选择出款配置'}), 400
    
    response = {
        'success': True,
        'message': f"""出款请求已提交
商户: {config['merchant']['name']}
环境: {config['merchant']['environment']}
国家: {config['payout']['countryName']}
支付方式: {config['payout']['paymentMethodName']}
订单号: {order_id}
金额: {trade_amount} {config['payout']['tradeCurrency']}
状态: 处理中
预计到账: 1-3个工作日"""
    }
    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
