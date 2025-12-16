const socket = io();
let currentUsername = prompt('Enter your username:') || 'Guest_' + Math.floor(Math.random() * 1000);

const messageInput = document.getElementById('messageInput');
const messageForm = document.getElementById('messageForm');
const messagesDiv = document.getElementById('messages');
const usersList = document.getElementById('usersList');
const userCount = document.getElementById('userCount');
const currentUserDisplay = document.getElementById('currentUser');

currentUserDisplay.textContent = currentUsername;

// Socket events
socket.on('connect', () => {
    socket.emit('set_username', { username: currentUsername });
});

socket.on('user_joined', (data) => {
    addSystemMessage(data.message);
    updateUserCount(data.user_count);
    socket.emit('get_users');
});

socket.on('user_left', (data) => {
    addSystemMessage(data.message);
    updateUserCount(data.user_count);
    socket.emit('get_users');
});

socket.on('load_messages', (messages) => {
    messages.forEach(msg => displayMessage(msg));
});

socket.on('receive_message', (data) => {
    displayMessage(data);
});

socket.on('users_list', (data) => {
    usersList.innerHTML = '';
    data.users.forEach(user => {
        const li = document.createElement('li');
        li.textContent = user.username;
        if (user.username === currentUsername) {
            li.textContent += ' (you)';
        }
        usersList.appendChild(li);
    });
});

// Send message
messageForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const message = messageInput.value.trim();
    if (message) {
        socket.emit('send_message', { message });
        messageInput.value = '';
    }
});

function displayMessage(data) {
    const div = document.createElement('div');
    
    // Assign CSS class based on message ownership
    div.className = data.username === currentUsername ? 'message own' : 'message';
    
    const info = document.createElement('div');
    info.className = 'message-info';
    info.textContent = data.username + ' • ' + data.timestamp;
    
    const text = document.createElement('div');
    text.className = 'message-text';
    text.textContent = data.message;
    
    div.appendChild(info);
    div.appendChild(text);
    messagesDiv.appendChild(div);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function addSystemMessage(text) {
    const div = document.createElement('div');
    div.className = 'system-message';
    div.textContent = text;
    messagesDiv.appendChild(div);
}

function updateUserCount(count) {
    userCount.textContent = count;
}

// Get users list on connect
socket.emit('get_users');
