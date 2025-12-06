// main chatbot class for the web interface
class Chatbot {
    constructor() {
        this.sessionId = null;
        this.apiBase = '';
        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        this.chatMessages = document.getElementById('chatMessages');
        this.userInput = document.getElementById('userInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.summaryBtn = document.getElementById('summaryBtn');
        this.clearBtn = document.getElementById('clearBtn');
        this.summaryModal = document.getElementById('summaryModal');
        this.closeModal = document.getElementById('closeModal');
        this.summaryContent = document.getElementById('summaryContent');
    }

    attachEventListeners() {
        // send button click
        this.sendBtn.addEventListener('click', () => this.sendMessage());

        // enter key to send
        this.userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // summary and clear buttons
        this.summaryBtn.addEventListener('click', () => this.showSummary());
        this.clearBtn.addEventListener('click', () => this.clearChat());

        // close modal handlers
        this.closeModal.addEventListener('click', () => this.hideModal());
        this.summaryModal.addEventListener('click', (e) => {
            if (e.target === this.summaryModal) {
                this.hideModal();
            }
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && this.summaryModal.classList.contains('active')) {
                this.hideModal();
            }
        });
    }

    async sendMessage() {
        const message = this.userInput.value.trim();
        
        if (!message) {
            return;
        }

        // disable input while we process
        this.setInputDisabled(true);
        this.addMessage(message, 'user');
        this.userInput.value = '';
        
        // show typing animation
        const typingId = this.showTypingIndicator();

        try {
            // send message to backend
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message,
                    session_id: this.sessionId
                })
            });

            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            // save session id and show response
            this.sessionId = data.session_id;
            this.removeTypingIndicator(typingId);
            this.addMessage(data.response, 'bot', data.sentiment);

        } catch (error) {
            console.error('Error:', error);
            this.removeTypingIndicator(typingId);
            this.addMessage('I encountered an error. Please try again.', 'bot', { label: 'Neutral' });
        } finally {
            this.setInputDisabled(false);
            this.userInput.focus();
        }
    }

    addMessage(text, sender, sentiment = null) {
        // remove welcome screen once we start chatting
        const welcomeMsg = this.chatMessages.querySelector('.welcome-message');
        if (welcomeMsg) {
            welcomeMsg.remove();
        }

        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = sender === 'user' ? 'U' : 'L+';

        const content = document.createElement('div');
        content.className = 'message-content';

        const textDiv = document.createElement('div');
        textDiv.className = 'message-text';
        textDiv.textContent = text;

        content.appendChild(textDiv);

        // show sentiment badge on bot messages
        if (sender === 'bot' && sentiment) {
            const badge = document.createElement('div');
            badge.className = `sentiment-badge ${sentiment.label.toLowerCase()}`;
            badge.textContent = `Sentiment: ${sentiment.label}`;
            content.appendChild(badge);
        }

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);

        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    showTypingIndicator() {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot';
        messageDiv.id = 'typing-indicator';

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = 'L+';

        const content = document.createElement('div');
        content.className = 'message-content';

        const typing = document.createElement('div');
        typing.className = 'typing-indicator';
        for (let i = 0; i < 3; i++) {
            const dot = document.createElement('div');
            dot.className = 'typing-dot';
            typing.appendChild(dot);
        }

        content.appendChild(typing);
        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);

        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();

        return 'typing-indicator';
    }

    removeTypingIndicator(id) {
        const indicator = document.getElementById(id);
        if (indicator) {
            indicator.remove();
        }
    }

    async showSummary() {
        if (!this.sessionId) {
            alert('No conversation to summarize. Please start a conversation first.');
            return;
        }

        try {
            const response = await fetch('/api/summary', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    session_id: this.sessionId
                })
            });

            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            this.displaySummary(data);
            this.summaryModal.classList.add('active');

        } catch (error) {
            console.error('Error:', error);
            alert('Failed to load summary. Please try again.');
        }
    }

    displaySummary(data) {
        const sentimentClass = data.final_sentiment.toLowerCase();
        const trendClass = data.trend ? data.trend.trend.toLowerCase() : 'stable';

        this.summaryContent.innerHTML = `
            <div class="summary-item">
                <h3>📊 Final Conversation Sentiment</h3>
                <p>
                    <span class="summary-value ${sentimentClass}">${data.final_sentiment}</span>
                </p>
                <p>Average Sentiment Score: <strong>${data.average_score.toFixed(3)}</strong></p>
            </div>

            ${data.trend ? `
            <div class="summary-item">
                <h3>📈 Trend Analysis</h3>
                <p>
                    Trend: <span class="trend-indicator ${trendClass}">${data.trend.trend}</span>
                </p>
                <p>First Half Average: <strong>${data.trend.first_half_avg.toFixed(3)}</strong></p>
                <p>Second Half Average: <strong>${data.trend.second_half_avg.toFixed(3)}</strong></p>
            </div>
            ` : ''}

            <div class="summary-item">
                <h3>📝 Conversation Statistics</h3>
                <p>Total Messages: <strong>${data.message_count}</strong></p>
            </div>
        `;
    }

    async clearChat() {
        if (!confirm('Are you sure you want to clear the conversation?')) {
            return;
        }

        if (this.sessionId) {
            try {
                await fetch('/api/clear', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        session_id: this.sessionId
                    })
                });
            } catch (error) {
                console.error('Error clearing chat:', error);
            }
        }

        // reset the chat UI
        this.chatMessages.innerHTML = `
            <div class="welcome-message">
                <div class="welcome-icon">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
                    </svg>
                </div>
                <h2>Welcome to Lia+</h2>
                <p>Your AI-powered customer service assistant</p>
                <p class="subtitle">I'm here to help! Start a conversation below.</p>
            </div>
        `;

        this.sessionId = null;
    }

    hideModal() {
        this.summaryModal.classList.remove('active');
    }

    setInputDisabled(disabled) {
        this.userInput.disabled = disabled;
        this.sendBtn.disabled = disabled;
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
}

// start the chatbot when page loads
document.addEventListener('DOMContentLoaded', () => {
    new Chatbot();
});

