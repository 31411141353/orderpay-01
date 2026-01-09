import requests
import json
from utils.create_sign import create_sign
from utils.ShangHai_time import get_current_time
from config.config import version, keyVersion, PROD_HOST, SIM_HOST, UAT_HOST, payout as api_endpoint, MERCHANTS, PAYOUT_CONFIGURATIONS


def payment(request_data):
    # 从请求数据中获取必要参数
    config_id = request_data.get('configId')
    order_number = request_data.get('orderId')
    trade_amount = request_data.get('tradeAmount')
    # 注意：出款功能当前基于预设配置，不需要处理前端传递的环境和密钥参数

    # 根据configId查找对应的配置信息
    selected_config = None
    for config in PAYOUT_CONFIGURATIONS:
        if config['id'] == config_id:
            selected_config = config
            break

    if not selected_config:
        return {"success": False, "message": "未找到指定的出款配置"}

    # 获取商户配置
    merchant_id = selected_config['merchant_id']
    merchant_config = MERCHANTS.get(merchant_id, {})
    environment = merchant_config.get('environment', 'SIM')
    app_id = merchant_config.get('appId', '')
    # 从配置中获取商户密钥
    merchant_key = merchant_config.get('merchantKey', '')

    # 获取出款配置
    payout_config = selected_config['payout']
    country = payout_config['country']
    payment_method = payout_config['paymentMethod']
    payment_type = payout_config['paymentType']
    trade_currency = payout_config['tradeCurrency']
    fields = payout_config['fields']

    # 根据环境选择HOST
    if environment == 'PROD':
        host = PROD_HOST
    elif environment == 'UAT':
        host = UAT_HOST
    else:
        host = SIM_HOST

    url = f"{host}/{api_endpoint}"

    # 构建收款人信息
    payee_info = {
        "paymentMethodType": payment_type
    }

    # 添加targetOrg
    if 'targetOrg' in fields:
        payee_info['targetOrg'] = fields['targetOrg']

    # 构建账户信息
    account_info = {}
    if 'payeeAccountNo' in fields:
        account_info['accountNo'] = fields['payeeAccountNo']
    elif 'payeePhone' in fields:
        account_info['accountNo'] = fields['payeePhone']

    if account_info:
        payee_info['accountInfo'] = account_info

    # 构建请求体
    request_body = {
        "version": version,
        "keyVersion": keyVersion,
        "requestTime": get_current_time(),
        "appId": app_id,
        "data": {
            "outTradeNo": order_number,
            "country": country,
            "method": payment_method,
            "sourceAccount": trade_currency,
            "trade": {
                "amount": trade_amount,
                "currency": trade_currency
            },
            "payeeInfo": payee_info,
            "remark": fields.get('remark', ''),
            "purpose": fields.get('purpose', '')
        }
    }

    # 根据环境生成签名
    if environment == 'SIM':
        signature = "testSign"
    else:
        json_request_body = json.dumps(
            request_body,
            ensure_ascii=False,
            separators=(',', ':'),
            sort_keys=True  # 确保字段按字母顺序排序
        )
        signature = create_sign(json_request_body, merchant_id, merchant_key)

    headers = {
        'Content-Type': 'application/json',
        'sign': signature
    }

    # 发送请求并返回响应
    response = requests.post(url, data=json_request_body.encode('utf-8'), headers=headers)
    return response.json()
