// CollegeBuddy Frontend JavaScript - Simple Chat Interface

class CollegeBuddy {
    constructor() {
        this.baseURL = window.location.origin;
        this.sessionId = this.generateSessionId();
        
        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        // Chat elements
        this.chatMessages = document.getElementById('chatMessages');
        this.chatInput = document.getElementById('chatInput');
        this.sendButton = document.getElementById('sendButton');
        
        // Other elements
        this.clearChatButton = document.getElementById('clearChatButton');
        this.loadingOverlay = document.getElementById('loadingOverlay');
        this.loadingText = document.getElementById('loadingText');
        
        // Example question buttons
        this.exampleQuestions = document.querySelectorAll('.example-question');
    }

    attachEventListeners() {
        // Chat functionality
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });
        
        // Clear chat button
        this.clearChatButton.addEventListener('click', () => this.clearChat());
        
        // Example question buttons
        this.exampleQuestions.forEach(button => {
            button.addEventListener('click', () => {
                const question = button.getAttribute('data-question');
                this.chatInput.value = question;
                this.sendMessage();
            });
        });
    }

    generateSessionId() {
        return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
    }

    async sendMessage() {
        const message = this.chatInput.value.trim();
        if (!message) return;
        
        // Add user message to chat
        this.addMessage('user', message);
        this.chatInput.value = '';
        
        // Disable input while processing
        this.chatInput.disabled = true;
        this.sendButton.disabled = true;
        
        try {
            // Show typing indicator
            const typingId = this.addMessage('bot', '💭 Thinking...');
            
            const response = await fetch(`${this.baseURL}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message,
                    session_id: this.sessionId
                })
            });
            
            // Remove typing indicator
            this.removeMessage(typingId);
            
            if (response.ok) {
                const data = await response.json();
                this.addMessage('bot', data.answer, data.sources);
            } else {
                const error = await response.json();
                this.addMessage('bot', `❌ Error: ${error.detail || 'Unknown error occurred'}`);
            }
        } catch (error) {
            console.error('Chat error:', error);
            this.addMessage('bot', '❌ Failed to connect to the server. Please try again.');
        } finally {
            // Re-enable input
            this.chatInput.disabled = false;
            this.sendButton.disabled = false;
            this.chatInput.focus();
        }
    }

    addMessage(sender, content, sources = []) {
        const messageId = 'msg_' + Date.now() + '_' + Math.random().toString(36).substr(2, 5);
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        messageDiv.id = messageId;
        
        let messageHTML = `<div class="message-content">`;
        
        if (sender === 'user') {
            messageHTML += `<strong>You:</strong> ${this.escapeHtml(content)}`;
        } else {
            messageHTML += `<strong>CollegeBuddy:</strong> ${this.escapeHtml(content)}`;
        }
        
        messageHTML += `</div>`;
        
        // Add sources if available
        if (sources && sources.length > 0) {
            messageHTML += `<div class="message-sources">
                <strong>📚 Sources:</strong> ${sources.map(s => this.escapeHtml(s)).join(', ')}
            </div>`;
        }
        
        messageDiv.innerHTML = messageHTML;
        this.chatMessages.appendChild(messageDiv);
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
        
        return messageId;
    }

    removeMessage(messageId) {
        const message = document.getElementById(messageId);
        if (message) {
            message.remove();
        }
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    clearChat() {
        // Keep the welcome message
        this.chatMessages.innerHTML = `
            <div class="message bot-message">
                <div class="message-content">
                    <strong>CollegeBuddy:</strong> Hello! I'm here to help you with college-related questions. 
                    Ask me anything about admissions, facilities, policies, examinations, or campus life!
                </div>
            </div>
        `;
    }

    showLoading(message) {
        this.loadingText.textContent = message;
        this.loadingOverlay.style.display = 'flex';
    }

    hideLoading() {
        this.loadingOverlay.style.display = 'none';
    }
}

// Initialize the application when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new CollegeBuddy();
});