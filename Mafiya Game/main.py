from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

players = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def connect():
    emit('message', {'data': 'خوش آمدید!'})

@socketio.on('join')
def handle_join(data):
    name = data['name']
    players.append(name)
    emit('update_players', players, broadcast=True)

@socketio.on('vote')
def handle_vote(data):
    emit('vote_result', f"رأی برای {data['target']}", broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=10000)
