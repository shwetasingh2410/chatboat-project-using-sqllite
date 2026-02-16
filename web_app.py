from flask import Flask, request, jsonify
from database import create_table, insert_chat, get_all_chats
from bot import get_response

app = Flask(__name__)
create_table()

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <body>
        <h1>Chatbot</h1>
        <div id="chat"></div>
        <input type="text" id="input" placeholder="Type message...">
        <button onclick="sendMessage()">Send</button>
        <script>
            function sendMessage() {
                let msg = document.getElementById('input').value;
                fetch('/chat', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({message: msg})})
                .then(r => r.json())
                .then(d => {document.getElementById('chat').innerHTML += '<p>You: ' + msg + '</p><p>Bot: ' + d.reply + '</p>'; document.getElementById('input').value = '';});
            }
        </script>
    </body>
    </html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json.get('message')
    bot_reply = get_response(user_msg)
    insert_chat(user_msg, bot_reply)
    return jsonify({'reply': bot_reply})

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)