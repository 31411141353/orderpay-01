import requests
import json
from utils.create_sign import create_sign
from utils.ShangHai_time import get_current_time
from config.config import version, keyVersion, PROD_HOST, SIM_HOST, UAT_HOST, orderAndPay as api_endpoint, MERCHANTS


def orderandpay(request_data):
    # 从请求数据中获取必要参数
    merchant_value = request_data.get('merchant')
    order_number = request_data.get('orderNumber')
    expire_time = request_data.get('expireTime')
    subject = request_data.get('subject')
    total_amount = request_data.get('totalAmount')
    country = request_data.get('country')
    currency = request_data.get('currency')
    payment_method = request_data.get('paymentMethodType')
    targetOrg = request_data.get('targetOrg')
    environment = request_data.get('environment')
    app_id = request_data.get('appId')
    merchant_key = request_data.get('merchantKey')

    # 如果没有获取到前端传递的app_id，则从配置文件中获取
    if not app_id:
        merchant_config = MERCHANTS.get(merchant_value, {})
        app_id = merchant_config.get('appId', '')

    # 如果没有获取到前端传递的environment，则从配置文件中获取
    if not environment:
        merchant_config = MERCHANTS.get(merchant_value, {})
        environment = merchant_config.get('environment', 'SIM')

    # 根据环境选择HOST
    if environment == 'PROD':
        host = PROD_HOST
    elif environment == 'UAT':
        host = UAT_HOST
    else:
        host = SIM_HOST

    url = f"{host}/{api_endpoint}"

    # 构建请求体
    request_body = {
        "version": version,
        "keyVersion": keyVersion,
        "requestTime": get_current_time(),
        "appId": app_id,
        "data": {
            "outTradeNo": order_number,
            "integrate": "Hosted_Checkout",
            "subject": subject,
            "totalAmount": total_amount,
            "country": country,
            "currency": currency,
            "expireTime": expire_time,
            "userId": "test",
            "frontCallbackUrl": "https://www.baidu.com/",
            "paymentDetail": {
                "paymentMethodType": payment_method,
                "targetOrg": targetOrg,
                "goodsDetails": [
                    {
                        "goodsId": "D012",
                        "goodsName": subject,
                        "quantity": "2",
                        "price": total_amount,
                        "showUrl": "http://baidu.com",
                        "goodsCategory": "食品"
                    }
                ],
                "shippingInfo": {
                    "firstName": "emma",
                    "lastName": "sim",
                    "phoneNo": "903224360628",
                    "email": "emma@qq.com",
                    "address1": "中国上海",
                    "city": "上海",
                    "country": "CN",
                    "zipCode": "06700"
                }
            }
        }
    }

    # 序列化请求体，确保在所有环境下都有定义
    json_request_body = json.dumps(
        request_body,
        ensure_ascii=False,
        separators=(',', ':'),
        sort_keys=True  # 确保字段按字母顺序排序
    )

    # 根据环境生成签名
    if environment == 'SIM':
        signature = "testSign"
    else:
        signature = create_sign(json_request_body, merchant_value, merchant_key)


    headers = {
        'Content-Type': 'application/json',
        'sign': signature
    }

    # 在发送请求前添加以下代码
    print("Final request to payment platform:", json_request_body)
    print("Request headers:", headers)

    # 发送请求并返回响应
    response = requests.post(url, data=json_request_body.encode('utf-8'), headers=headers)
    print("Payment platform response:", response.text)

    return response.json()