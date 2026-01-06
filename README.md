# 支付管理系统 - Flask版本

这是一个使用Flask构建的支付管理系统，包含下单和出款功能。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 运行

## 功能特性

- 下单功能 (`/contact`)
  - 商户配置管理
  - 订单信息填写
  - 支付详情配置
  
- 出款功能 (`/payout`)
  - 预设出款配置选择
  - 多国家/地区支持
  - 收款方信息管理

## 项目结构

```
.
├── app.py              # Flask应用主文件
├── templates/          # Jinja2模板目录
│   ├── base.html      # 基础模板
│   ├── contact.html   # 下单页面
│   └── payout.html    # 出款页面
├── static/            # 静态资源目录
│   ├── css/
│   │   └── styles.css # 样式文件
│   └── js/
│       ├── main.js    # 公共JS
│       ├── contact.js # 下单页面JS
│       └── payout.js  # 出款页面JS
└── requirements.txt   # Python依赖
