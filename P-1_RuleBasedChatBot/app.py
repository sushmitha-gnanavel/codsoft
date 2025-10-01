from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    data = request.get_json()
    user_input = data.get('user_input', '').lower()

    # Rule-based responses
    if "hello" in user_input or "hi" in user_input:
        result = "Hello! How can I assist you today?"
    elif "how are you" in user_input:
        result = "I am good.Thanks for asking."
    elif "help" in user_input:
        result = "Sure! I am here to help you.What do you want ?"
    elif "your name" in user_input or "who are you" in user_input:
        result = "I'm your friendly rule-based chatbot built with Flask!"
    elif "time" in user_input:
        result = f"The current time is {datetime.now().strftime('%H:%M:%S')}."
    elif "bye" in user_input or "goodbye" in user_input:
        result = "Goodbye! Have a great day!"
    else:
        result = "I am sorry. I am still learning"

    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)