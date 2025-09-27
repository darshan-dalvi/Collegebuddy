// Modern CollegeBuddy Frontend - Premium Interface

class CollegeBuddy {
    constructor() {
        this.baseURL = window.location.origin;
        this.sessionId = this.generateSessionId();
        this.isTyping = false;
        
        this.initializeElements();
        this.attachEventListeners();
        this.hideSuggestions();
    }

    initializeElements() {
        // Chat elements
        this.chatMessages = document.getElementById('chatMessages');
        this.chatInput = document.getElementById('chatInput');
        this.sendButton = document.getElementById('sendButton');
        this.suggestions = document.getElementById('suggestions');
        
        // Action elements
        this.clearChatButton = document.getElementById('clearChatButton');
        this.loadingOverlay = document.getElementById('loadingOverlay');
        this.loadingText = document.getElementById('loadingText');
        
        // Suggestion chips
        this.suggestionChips = document.querySelectorAll('.suggestion-chip');
    }

    attachEventListeners() {
        // Chat functionality
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Input feedback
        this.chatInput.addEventListener('input', () => this.handleInputChange());
        
        // Clear chat button
        this.clearChatButton.addEventListener('click', () => this.clearChat());
        
        // Suggestion chips
        this.suggestionChips.forEach(chip => {
            chip.addEventListener('click', () => {
                const question = chip.getAttribute('data-question');
                this.chatInput.value = question;
                this.sendMessage();
            });
        });
        
        // Menu items (for future functionality)
        document.querySelectorAll('.menu-item').forEach(item => {
            item.addEventListener('click', () => this.handleMenuClick(item));
        });
    }

    generateSessionId() {
        return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
    }

    handleInputChange() {
        const hasText = this.chatInput.value.trim().length > 0;
        this.sendButton.disabled = !hasText || this.isTyping;
    }

    handleMenuClick(item) {
        // Remove active class from all items
        document.querySelectorAll('.menu-item').forEach(i => i.classList.remove('active'));
        // Add active class to clicked item
        item.classList.add('active');
    }

    async sendMessage() {
        const message = this.chatInput.value.trim();
        if (!message || this.isTyping) return;
        
        // Hide suggestions after first message
        this.hideSuggestions();
        
        // Add user message
        this.addUserMessage(message);
        this.chatInput.value = '';
        this.handleInputChange();
        
        // Set typing state
        this.isTyping = true;
        this.updateSendButton();
        
        // Add typing indicator
        const typingId = this.addTypingIndicator();
        
        try {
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
                this.addBotMessage(data.answer, data.sources);
            } else {
                const error = await response.json();
                this.addBotMessage(`❌ I apologize, but I encountered an error: ${error.detail || 'Please try again.'}`, [], true);
            }
        } catch (error) {
            console.error('Chat error:', error);
            this.removeMessage(typingId);
            this.addBotMessage('❌ I\'m having trouble connecting right now. Please check your connection and try again.', [], true);
        } finally {
            this.isTyping = false;
            this.updateSendButton();
            this.chatInput.focus();
        }
    }

    addUserMessage(message) {
        const messageGroup = document.createElement('div');
        messageGroup.className = 'message-group user-group';
        messageGroup.innerHTML = `
            <div class="message-avatar">
                <div class="avatar-icon">👤</div>
            </div>
            <div class="message-content">
                <div class="message-header">
                    <span class="sender-name">You</span>
                    <span class="message-time">${this.getCurrentTime()}</span>
                </div>
                <div class="message-text">${this.escapeHtml(message)}</div>
            </div>
        `;
        
        this.chatMessages.appendChild(messageGroup);
        this.scrollToBottom();
    }

    addBotMessage(message, sources = [], isError = false) {
        const messageGroup = document.createElement('div');
        messageGroup.className = 'message-group bot-group';
        
        const formattedMessage = isError ? this.escapeHtml(message) : this.formatBotMessage(message);
        
        messageGroup.innerHTML = `
            <div class="message-avatar">
                <div class="avatar-icon">${isError ? '⚠️' : '🎓'}</div>
            </div>
            <div class="message-content">
                <div class="message-header">
                    <span class="sender-name">CollegeBuddy</span>
                    <span class="message-time">${this.getCurrentTime()}</span>
                </div>
                <div class="message-text">${formattedMessage}</div>
            </div>
        `;
        
        this.chatMessages.appendChild(messageGroup);
        this.scrollToBottom();
    }

    addTypingIndicator() {
        const messageId = 'typing_' + Date.now();
        const messageGroup = document.createElement('div');
        messageGroup.className = 'message-group bot-group';
        messageGroup.id = messageId;
        messageGroup.innerHTML = `
            <div class="message-avatar">
                <div class="avatar-icon">🎓</div>
            </div>
            <div class="message-content">
                <div class="message-header">
                    <span class="sender-name">CollegeBuddy</span>
                    <span class="message-time">${this.getCurrentTime()}</span>
                </div>
                <div class="typing-indicator">
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                </div>
            </div>
        `;
        
        this.chatMessages.appendChild(messageGroup);
        this.scrollToBottom();
        return messageId;
    }

    removeMessage(messageId) {
        const message = document.getElementById(messageId);
        if (message) {
            message.remove();
        }
    }

    updateSendButton() {
        this.sendButton.disabled = this.isTyping || !this.chatInput.value.trim();
        
        if (this.isTyping) {
            this.sendButton.innerHTML = `
                <div style="width: 16px; height: 16px; border: 2px solid rgba(255,255,255,0.3); border-top: 2px solid white; border-radius: 50%; animation: spin 1s linear infinite;"></div>
            `;
        } else {
            this.sendButton.innerHTML = `
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="m22 2-7 20-4-9-9-4Z"/>
                    <path d="M22 2 11 13"/>
                </svg>
            `;
        }
    }

    hideSuggestions() {
        if (this.suggestions) {
            this.suggestions.style.display = 'none';
        }
    }

    showSuggestions() {
        if (this.suggestions) {
            this.suggestions.style.display = 'block';
        }
    }

    formatBotMessage(message) {
        // Convert the message to proper Markdown-style formatting
        let formatted = message;
        
        // First, clean up any existing formatting issues
        formatted = formatted.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
        
        // Handle step-by-step formatting with ### headers
        formatted = formatted.replace(/### (\d+)\. (.+?)(?=###|\n\n|$)/gs, '<div class="step-section"><h4>$1. $2</h4></div>');
        
        // Handle numbered sections with --- separators
        formatted = formatted.replace(/--- ### (\d+)\. (.+?)(?=--- ###|\n\n|$)/gs, '<div class="step-section"><h4>$1. $2</h4></div>');
        
        // Convert bullet points and sub-items
        formatted = formatted.replace(/^- (.+)$/gm, '<li>$1</li>');
        formatted = formatted.replace(/^• (.+)$/gm, '<li>$1</li>');
        
        // Handle nested bullet points
        formatted = formatted.replace(/\| (.+)$/gm, '<li class="sub-item">$1</li>');
        
        // Convert requirements sections
        formatted = formatted.replace(/\*\*([^*]+)\*\* \| (.+?)(?=\*\*|\n|$)/g, '<div class="requirement-item"><strong>$1:</strong> $2</div>');
        
        // Wrap consecutive <li> items in <ul> tags
        formatted = formatted.replace(/(<li>.*<\/li>)/gs, (match) => {
            return '<ul>' + match + '</ul>';
        });
        
        // Clean up any double ul tags
        formatted = formatted.replace(/<\/ul>\s*<ul>/g, '');
        
        // Add proper paragraph breaks
        formatted = formatted.split('\n\n').map(para => {
            if (para.trim() && !para.includes('<h4>') && !para.includes('<ul>') && !para.includes('<div class=')) {
                return '<p>' + para.trim() + '</p>';
            }
            return para;
        }).join('\n\n');
        
        return formatted;
    }

    getCurrentTime() {
        const now = new Date();
        return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    scrollToBottom() {
        setTimeout(() => {
            this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
        }, 100);
    }

    clearChat() {
        // Clear all messages except the welcome message
        this.chatMessages.innerHTML = `
            <div class="message-group bot-group">
                <div class="message-avatar">
                    <div class="avatar-icon">🎓</div>
                </div>
                <div class="message-content">
                    <div class="message-header">
                        <span class="sender-name">CollegeBuddy</span>
                        <span class="message-time">${this.getCurrentTime()}</span>
                    </div>
                    <div class="message-text">
                        Hello! I'm here to help you with college-related questions. Ask me anything about admissions, facilities, policies, examinations, or campus life!
                    </div>
                </div>
            </div>
        `;
        
        // Show suggestions again
        this.showSuggestions();
        
        // Focus input
        this.chatInput.focus();
    }

    showLoading(message) {
        this.loadingText.textContent = message;
        this.loadingOverlay.style.display = 'flex';
    }

    hideLoading() {
        this.loadingOverlay.style.display = 'none';
    }

    // Add mobile sidebar toggle functionality
    toggleSidebar() {
        const sidebar = document.querySelector('.sidebar');
        sidebar.classList.toggle('open');
    }
}

// Initialize the application when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new CollegeBuddy();
    
    // Add mobile menu button if needed
    if (window.innerWidth <= 768) {
        const header = document.querySelector('.chat-header');
        const menuBtn = document.createElement('button');
        menuBtn.className = 'action-btn mobile-menu-btn';
        menuBtn.innerHTML = `
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M3 12h18M3 6h18M3 18h18"/>
            </svg>
        `;
        menuBtn.addEventListener('click', () => {
            document.querySelector('.sidebar').classList.toggle('open');
        });
        header.querySelector('.header-actions').prepend(menuBtn);
    }
});

// Handle responsive behavior
window.addEventListener('resize', () => {
    if (window.innerWidth > 768) {
        document.querySelector('.sidebar').classList.remove('open');
    }
});