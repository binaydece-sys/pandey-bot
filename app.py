from flask import Flask, request
import requests
import os
app = Flask(__name__)
VERIFY_TOKEN = "drvikash123"
WHATSAPP_TOKEN = "APNA_TOKEN_YAHAN_DAALO"
PHONE_NUMBER_ID = "APNA_PHONE_NUMBER_ID_YAHAN_DAALO"
users = {}
def send_message(to, text):
    url = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}}
    requests.post(url, headers=headers, json=data)
@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get('hub.verify_token') == VERIFY_TOKEN:
        return request.args.get('hub.challenge')
    return "Token galat hai", 403
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    try:
        value = data['entry'][0]['changes'][0]['value']
        if 'messages' not in value: return "OK", 200
        msg = value['messages'][0]
        from_no = msg['from']
        text = msg.get('text', {}).get('body', '').strip().lower()
        if text in ["hi","hello","hey","namaste"]:
            send_message(from_no, "Namaste! 🙏\nDr. Vikash Clinic, Haridwar me swagat hai.\n\n1. Appointment ke liye 1 likhe\n2. Stress / Neend ke liye 2 likhe\n3. Address ke liye 3 likhe\n4. Doctor se baat ke liye 4 likhe")
        elif text == "1":
            send_message(from_no, "Appointment ke liye apna Naam, Age, Sheher, Samasya bheje. Jaise: Ramesh, 35, Haridwar, Stress")
        elif text == "3":
            send_message(from_no, "📍 Dr. Vikash Clinic, Haridwar\n📞 8077887329\n🕙 Subah 10-2, Shaam 5-8")
        else:
            send_message(from_no, "Dhanyavaad! Dr. Vikash ki team aapko call karegi. Clinic: Haridwar | Phone: 8077887329")
    except Exception as e: print(e)
    return "OK", 200
@app.route('/')
def home(): return "Dr Vikash Bot Chal Raha Hai"
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
