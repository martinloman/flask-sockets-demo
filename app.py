from flask import Flask, render_template, request, session
from flask_socketio import SocketIO, emit, join_room, leave_room
import uuid
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-for-local')
socketio = SocketIO(app)

# Store active users
users = {}
# Store chat messages
messages = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    user_id = str(uuid.uuid4())[:8]
    session['user_id'] = user_id
    
    # Store user with temporary username
    users[user_id] = {'username': f'User_{user_id}', 'sid': request.sid}
    
    print(f'User connected. Total users: {len(users)}')

@socketio.on('set_username')
def handle_set_username(data):
    user_id = session.get('user_id')
    if user_id and user_id in users:
        old_username = users[user_id]['username']
        new_username = data.get('username', '').strip()
        
        if new_username:
            users[user_id]['username'] = new_username
            
            # Send chat history to new user
            emit('load_messages', messages)
            
            # Notify all clients about username update
            emit('user_joined', {
                'username': new_username,
                'user_count': len(users),
                'message': f'{new_username} joined the chat'
            }, broadcast=True)
            
            print(f'User {old_username} changed username to {new_username}')

@socketio.on('disconnect')
def handle_disconnect():
    user_id = session.get('user_id')
    if user_id in users:
        username = users[user_id]['username']
        del users[user_id]
        
        emit('user_left', {
            'username': username,
            'user_count': len(users),
            'message': f'{username} left the chat'
        }, broadcast=True)
        
        print(f'User {username} disconnected. Total users: {len(users)}')

@socketio.on('send_message')
def handle_message(data):
    user_id = session.get('user_id')
    if user_id and user_id in users:
        username = users[user_id]['username']
        message_text = data.get('message', '').strip()
        
        if message_text:
            message_obj = {
                'username': username,
                'message': message_text,
                'timestamp': datetime.now().strftime('%H:%M:%S'),
                'user_id': user_id
            }
            messages.append(message_obj)
            
            # Broadcast message to all connected clients
            emit('receive_message', message_obj, broadcast=True)

@socketio.on('get_users')
def handle_get_users():
    user_list = [{'username': user['username'], 'user_id': user_id} 
                 for user_id, user in users.items()]
    emit('users_list', {'users': user_list})

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
