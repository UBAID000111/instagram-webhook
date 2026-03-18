from flask import Flask, request

app = Flask(__name__)

# 🔐 MUST MATCH EXACTLY WITH META DASHBOARD
VERIFY_TOKEN = "ubaid-webhook-123"

# =========================
# ✅ WEBHOOK VERIFICATION (GET)
# =========================
@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    print("MODE:", mode)
    print("TOKEN:", token)
    print("CHALLENGE:", challenge)

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("✅ WEBHOOK VERIFIED SUCCESSFULLY")
        return challenge, 200
    else:
        print("❌ VERIFICATION FAILED")
        return "Verification failed", 403


# =========================
# ✅ RECEIVE EVENTS (POST)
# =========================
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    print("📩 NEW EVENT RECEIVED:")
    print(data)

    # Always respond 200 fast (IMPORTANT for Meta)
    return "EVENT_RECEIVED", 200


# =========================
# ✅ ROOT ROUTE (TEST)
# =========================
@app.route("/")
def home():
    return "Instagram Webhook Running 🚀"


# =========================
# 🚀 RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)