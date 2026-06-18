from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import datetime


app = Flask(__name__)
app.secret_key = "healthcare_secret_key"

# Simple Q&A dictionary
qa_dict = {
    "fever": "For fever, take rest, drink fluids, and consult a doctor if it persists.",
    "headache": "Headaches may be caused by stress or dehydration, Rest is recommended.",
    "cold": "For cold, drink warm fluids and take adequate rest.",
    "cough": "For cough, drink warm fluids and consider honey. See a doctor if it lasts more than 7 days.",
    "stomach pain": "For stomach pain, avoid heavy meals and consult a doctor if pain persists.",
    "appointment": "You can book an appointment with our doctor from Monday to Saturday at 9 am to 5pm✍."
}

# Function to get bot response
import string

def get_bot_response(message):
    message = message.lower().translate(str.maketrans('', '', string.punctuation)).strip()
    for keyword in qa_dict:
        if keyword in message:
            return qa_dict[keyword]
    return "I'm not sure. Please describe your symptoms clearly."

# Login page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["username"] = request.form["name"]
        return redirect(url_for("chat"))
    return render_template("login.html")

# Chat page
@app.route("/chat")
def chat():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("chat.html", user=session["username"])

# Sending message
@app.route("/send", methods=["POST"])
def send():
    user_msg = request.json["message"]
    bot_reply = get_bot_response(user_msg)
    timestamp = datetime.datetime.now().strftime("%H:%M")
    return jsonify({
        "user": user_msg,
        "bot": bot_reply,
        "time": timestamp
    })

if __name__ == "__main__":
    app.run(debug=True)
