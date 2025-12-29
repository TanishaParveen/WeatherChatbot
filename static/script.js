// DOM Elements
const chatContainer = document.getElementById('chat');
const cityInput = document.getElementById('city');

// Add a message to the chat
function addMessage(sender, message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = sender;
    
    // Replace newlines with <br> for HTML display
    const formattedMessage = message.replace(/\n/g, '<br>');
    messageDiv.innerHTML = formattedMessage;
    
    chatContainer.appendChild(messageDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    
    // Add typing indicator for bot messages
    if (sender === 'bot') {
        messageDiv.style.opacity = '0';
        messageDiv.style.transform = 'translateY(10px)';
        setTimeout(() => {
            messageDiv.style.transition = 'opacity 0.3s, transform 0.3s';
            messageDiv.style.opacity = '1';
            messageDiv.style.transform = 'translateY(0)';
        }, 50);
    }
}

// Send message to the server and get weather data
async function sendMessage() {
    const city = cityInput.value.trim();
    if (!city) return;
    
    // Add user message to chat
    addMessage('user', city);
    cityInput.value = '';
    
    // Show typing indicator
    const typingIndicator = document.createElement('div');
    typingIndicator.className = 'bot';
    typingIndicator.id = 'typing-indicator';
    typingIndicator.innerHTML = 'Checking weather...';
    chatContainer.appendChild(typingIndicator);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    
    try {
        const response = await fetch('/get_weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ city: city })
        });
        
        const data = await response.json();
        
        // Remove typing indicator
        document.getElementById('typing-indicator')?.remove();
        
        // Add bot's response
        addMessage('bot', data.reply);
        
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('typing-indicator')?.remove();
        addMessage('bot', 'Sorry, there was an error processing your request. Please try again later.');
    }
}

// Handle Enter key press
cityInput.addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
});

// Add animation to chat container on load
document.addEventListener('DOMContentLoaded', () => {
    chatContainer.style.opacity = '0';
    chatContainer.style.transform = 'translateY(20px)';
    chatContainer.style.transition = 'opacity 0.5s, transform 0.5s';
    
    setTimeout(() => {
        chatContainer.style.opacity = '1';
        chatContainer.style.transform = 'translateY(0)';
    }, 300);
});
