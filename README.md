# Flask Chat Application with Socket.IO

A real-time chat application built with Flask and Socket.IO with a beautiful modern UI.

## Features

- **Real-time messaging** using WebSocket (Socket.IO)
- **User presence tracking** - see who's online
- **Message history** - new users see previous messages
- **System notifications** - join/leave announcements
- **Responsive design** - works on desktop and mobile
- **Beautiful UI** - modern gradient design with smooth animations
- **Auto-scroll** - messages automatically scroll to the latest

## Project Structure

```
flask-sockets-demo/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Chat interface template
└── static/
    ├── css/
    │   └── style.css     # Styling
    └── js/
        └── chat.js       # Client-side Socket.IO logic
```

## Installation

1. **Create a virtual environment** (optional but recommended):
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask development server:
   ```cmd
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Open multiple browser tabs/windows to test real-time messaging

## How to Use

1. When you first visit the app, a username is automatically generated and saved in your browser
2. Messages are displayed in real-time to all connected users
3. You can see active users in the sidebar
4. System notifications show when users join or leave
5. Message history is displayed to new users when they connect

## Technologies Used

- **Backend**: Flask, Python-SocketIO
- **Frontend**: HTML5, CSS3, JavaScript, Socket.IO Client
- **WebSocket**: Real-time bidirectional communication

## Customization

### Change Port
Edit `app.py` and modify the port number:
```python
socketio.run(app, debug=True, host='0.0.0.0', port=5000)
```

### Change Secret Key
For production, update the SECRET_KEY in `app.py`:
```python
app.config['SECRET_KEY'] = 'your-secure-secret-key'
```

### Customize Colors
Edit `static/css/style.css` to change the gradient colors and theme.

## Notes

- This is a simple demonstration app. For production use, implement proper authentication and data validation.
- Messages are stored in server memory and will be lost on restart.
- For persistent storage, integrate a database like PostgreSQL or MongoDB.

## Troubleshooting

**"Connection refused"**: Make sure the Flask server is running and accessible at the configured host/port.

**"Module not found"**: Run `pip install -r requirements.txt` to install all dependencies.

**Port already in use**: Change the port number in `app.py`.
