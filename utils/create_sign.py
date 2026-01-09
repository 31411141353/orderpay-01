import base64
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from config.config import MERCHANTS


def create_sign(request_body, merchant_id=None, private_key_str=None):
    # 优先使用传入的密钥，如果没有则从配置文件获取
    if not private_key_str and merchant_id:
        private_key_str = MERCHANTS.get(merchant_id, {}).get('merchantKey', '')

    # 检查私钥是否存在
    if not private_key_str:
        raise ValueError(f"Merchant {merchant_id} does not have a private key configured")

    # 确保私钥格式正确（添加PEM头部和尾部如果缺失）
    if not private_key_str.startswith('-----BEGIN'):
        # 尝试添加标准RSA私钥格式头部和尾部
        private_key_str = f"-----BEGIN PRIVATE KEY-----\n{private_key_str}\n-----END PRIVATE KEY-----"

    try:
        # 加载私钥
        private_key = RSA.import_key(private_key_str)

        # 生成签名
        hash_obj = SHA256.new(request_body.encode('utf-8'))
        signer = pkcs1_15.new(private_key)
        signature = signer.sign(hash_obj)

        return base64.b64encode(signature).decode('utf-8')
    except ValueError as e:
        # 提供更详细的错误信息
        raise ValueError(f"Failed to import RSA key for merchant {merchant_id}: {str(e)}. Key format may be incorrect.")
    except Exception as e:
        # 处理其他可能的异常
        raise Exception(f"An unexpected error occurred while creating signature for merchant {merchant_id}: {str(e)}")