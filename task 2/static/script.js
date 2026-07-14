// Theme Toggle
function toggleTheme() {
    document.body.classList.toggle('dark-mode');
    const themeBtn = document.getElementById('theme-btn');
    const icon = themeBtn.querySelector('i');
    
    if (document.body.classList.contains('dark-mode')) {
        icon.classList.replace('fa-moon', 'fa-sun');
        themeBtn.innerHTML = '<i class="fas fa-sun"></i> Light Mode';
    } else {
        icon.classList.replace('fa-sun', 'fa-moon');
        themeBtn.innerHTML = '<i class="fas fa-moon"></i> Dark Mode';
    }
}

// Handle Enter Key Press
function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendQuestion();
    }
}

// Quick Question Click
function sendQuickQuestion(questionText) {
    const inputField = document.getElementById('user-input');
    inputField.value = questionText;
    sendQuestion();
}

// Add Message to DOM
function addMessage(text, sender, metaData = null) {
    const chatHistory = document.getElementById('chat-history');
    
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);
    
    const avatar = document.createElement('div');
    avatar.classList.add('avatar', `${sender}-avatar`);
    avatar.innerHTML = sender === 'user' ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';
    
    const contentDiv = document.createElement('div');
    contentDiv.classList.add('message-content');
    
    const p = document.createElement('p');
    p.textContent = text;
    contentDiv.appendChild(p);
    
    // Add Metadata (Matched FAQ, Score, Copy Button) for bot messages
    if (sender === 'bot') {
        const actionsDiv = document.createElement('div');
        actionsDiv.classList.add('message-actions');
        
        // Copy Button
        const copyBtn = document.createElement('button');
        copyBtn.classList.add('copy-btn');
        copyBtn.innerHTML = '<i class="fas fa-copy"></i>';
        copyBtn.onclick = () => copyMessage(text);
        copyBtn.title = "Copy to clipboard";
        actionsDiv.appendChild(copyBtn);
        
        // Metadata badges
        if (metaData) {
            if (metaData.matched_question) {
                const matchBadge = document.createElement('span');
                matchBadge.classList.add('badge');
                matchBadge.textContent = 'FAQ Match';
                actionsDiv.appendChild(matchBadge);
            }
            if (metaData.score !== undefined) {
                const scoreBadge = document.createElement('span');
                scoreBadge.classList.add('badge');
                scoreBadge.textContent = `Score: ${metaData.score}`;
                actionsDiv.appendChild(scoreBadge);
            }
        }
        
        contentDiv.appendChild(actionsDiv);
    }
    
    const timeSpan = document.createElement('span');
    timeSpan.classList.add('timestamp');
    const now = new Date();
    timeSpan.textContent = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    contentDiv.appendChild(timeSpan);
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    
    chatHistory.appendChild(messageDiv);
    
    // Auto Scroll
    scrollToBottom();
}

// Auto Scroll to Bottom
function scrollToBottom() {
    const chatHistory = document.getElementById('chat-history');
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

// Show/Hide Typing Indicator
function showTyping() {
    const typingIndicator = document.getElementById('typing-indicator');
    typingIndicator.classList.add('active');
    scrollToBottom();
}

function hideTyping() {
    const typingIndicator = document.getElementById('typing-indicator');
    typingIndicator.classList.remove('active');
}

// Copy Message to Clipboard
function copyMessage(text) {
    navigator.clipboard.writeText(text).then(() => {
        // Optional: show a small toast notification here
        console.log("Message copied to clipboard!");
    }).catch(err => {
        console.error("Failed to copy message: ", err);
    });
}

// Send Question to Backend
async function sendQuestion() {
    const inputField = document.getElementById('user-input');
    const question = inputField.value.trim();
    
    if (!question) return;
    
    // Add user message to UI
    addMessage(question, 'user');
    
    // Clear input
    inputField.value = '';
    
    // Show typing animation
    showTyping();
    
    try {
        // AJAX Fetch Call
        const response = await fetch('/ask', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question: question })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Hide typing animation
        hideTyping();
        
        // Add bot message to UI
        addMessage(data.answer, 'bot', data);
        
    } catch (error) {
        console.error("Error communicating with backend:", error);
        hideTyping();
        addMessage("Sorry, I am having trouble connecting to the server. Please try again later.", 'bot');
    }
}

// Export Chat History
function exportChat() {
    const chatHistory = document.getElementById('chat-history');
    const messages = chatHistory.querySelectorAll('.message');
    let chatText = "--- CodeAlpha AI Assistant Chat Export ---\n\n";
    
    messages.forEach(msg => {
        const sender = msg.classList.contains('user') ? "You" : "AlphaBot";
        const content = msg.querySelector('.message-content p').textContent;
        const time = msg.querySelector('.timestamp').textContent;
        chatText += `[${time}] ${sender}:\n${content}\n\n`;
    });
    
    // Create blob and download
    const blob = new Blob([chatText], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Chat_Export.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Clear Chat History
function clearChat() {
    if(confirm("Are you sure you want to clear the conversation?")) {
        const chatHistory = document.getElementById('chat-history');
        // Keep the initial welcome message
        const welcomeMessage = chatHistory.firstElementChild;
        chatHistory.innerHTML = '';
        if (welcomeMessage) {
            chatHistory.appendChild(welcomeMessage);
        }
        console.log("Chat cleared.");
    }
}
