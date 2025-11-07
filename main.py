from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# 从环境变量读取飞书 webhook
FEISHU_WEBHOOK = os.environ.get("FEISHU_WEBHOOK")

@app.route("/tokenview-webhook", methods=["POST"])
def tokenview_webhook():
    try:
        data = request.json
        print("✅ 收到 Tokenview 推送:", data)

        msg = {
            "msg_type": "text",
            "content": {
                "text": f"💰 Tokenview 通知：\n{data}"
            }
        }

        resp = requests.post(FEISHU_WEBHOOK, json=msg)
        print("📨 飞书返回:", resp.text)

        return jsonify({"status": "ok"})
    except Exception as e:
        print("❌ 错误:", e)
        return jsonify({"status": "error", "msg": str(e)}), 500


@app.route("/", methods=["GET"])
def home():
    return "Tokenview → Feishu Webhook 正常运行中 🚀"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
