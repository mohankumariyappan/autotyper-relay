from flask import Flask, request, Response
import time

app = Flask(__name__)

# In-memory store: { session_id: { "text": "...", "timestamp": 123 } }
store = {}

@app.route('/send/<session_id>', methods=['POST'])
def send(session_id):
    text = request.get_data(as_text=True)
    store[session_id] = { "text": text, "timestamp": time.time() }
    return "OK", 200

@app.route('/get/<session_id>', methods=['GET'])
def get(session_id):
    entry = store.get(session_id)
    if entry:
        return Response(entry["text"], mimetype='text/plain')
    return Response("", mimetype='text/plain')

@app.route('/pop/<session_id>', methods=['GET'])
def pop(session_id):
    """Get and clear — so PC only receives once"""
    entry = store.pop(session_id, None)
    if entry:
        return Response(entry["text"], mimetype='text/plain')
    return Response("", mimetype='text/plain')

@app.route('/')
def index():
    return "AutoTyper Relay — OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
