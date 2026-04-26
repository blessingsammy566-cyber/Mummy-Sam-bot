from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)
@app.route('/')
def home():
    return 'Mummy Sam Bot is LIVE! ✅'
def auto_reply(message):
    message = message.lower()
    if "hi" in message or "hello" in message:
        return "Hello!👋 Welcome to Mummy Sam shop. How can we help you?"
    elif "location" in message or "where" in message:
        return "12, Ekhewan Road, Benin City, Edo State."
    elif "price" in message or "how much" in message:
        return "Our prices:\n- Garri: ₦2,000\n- Beans: ₦350\n- Rice: ₦200"
    elif "time" in message or "open" in message:
        return "Open Mon-Sat 8am-7pm, Sun 2pm-6pm."
    elif "order" in message or "buy" in message:
        return "To order, send: Item + Name + Location"
    else:
        return "Ask me about: prices, location, opening time, or how to order."

@app.route("/whatsapp", methods=['POST'])
def whatsapp_bot():
    incoming_msg = request.values.get('Body', '')
    resp = MessagingResponse()
    msg = resp.message()
    msg.body(auto_reply(incoming_msg))
    return str(resp)

@app.route("/")
def home():
    return "Mummy Sam Bot is LIVE! ✅"
