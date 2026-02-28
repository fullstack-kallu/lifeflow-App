class ChatAssistant {
    constructor() {
        this.responses = {
            // Emergency blood requests
            'emergency': [
                'For emergency blood requests, please visit our emergency page and select your blood group and district to find available donors.',
                'In case of emergency, you can search for donors by blood group and location on our emergency page.',
                'Emergency blood needs can be addressed by contacting nearby hospitals or using our donor search feature.'
            ],
            'urgent': [
                'For urgent blood requirements, use our emergency donor search to find eligible donors in your area.',
                'Urgent requests are prioritized. Please provide your blood group and location details.'
            ],
            'blood request': [
                'To request blood, visit the emergency section and specify your blood group and district.',
                'Blood requests can be made through our hospital network. Contact your nearest approved hospital.'
            ],

            // Donor availability
            'donor': [
                'Donors must be at least 18 years old, weigh over 50kg, and not have donated blood in the last 90 days.',
                'Eligible donors can register and check their availability status in their profile.',
                'Donor availability depends on last donation date, health status, and eligibility criteria.'
            ],
            'availability': [
                'Donor availability is checked based on last donation date (90-day rule) and health eligibility.',
                'Check your eligibility status in your profile to see if you can donate now.'
            ],
            'eligible': [
                'Eligibility requirements: Age 18+, weight 50kg+, no recent donation (90 days), good health.',
                'Check your eligibility status by logging into your account and viewing your profile.'
            ],

            // Profile management
            'profile': [
                'You can view and edit your profile information including personal details, donation history, and eligibility status.',
                'Profile management allows you to update your contact information, view donation history, and check eligibility.'
            ],
            'edit profile': [
                'To edit your profile, go to your dashboard and click on "Edit Profile" to update your information.',
                'Profile updates include changing contact details, address, and donation preferences.'
            ],
            'donation history': [
                'Your donation history shows all your past donations, dates, and hospital information.',
                'View your donation history in your profile to track your contributions and eligibility dates.'
            ],

            // Contact details
            'contact': [
                'For contact information, visit our contact page or reach out to nearby hospitals.',
                'Contact details for hospitals are available in our hospital directory.',
                'You can find contact information for blood banks and hospitals in your district.'
            ],
            'hospital': [
                'Hospital contact details are available in our hospital list. Search by district to find nearby facilities.',
                'Approved hospitals have their contact information listed in our directory.'
            ],
            'help': [
                'I can help you with information about emergency blood requests, donor availability, profile management, and contact details.',
                'Ask me about blood donation eligibility, emergency procedures, or how to update your profile.'
            ],

            // Default responses
            'default': [
                'I\'m here to help with questions about blood donation, emergency requests, donor eligibility, and contact information.',
                'Please ask about emergency blood needs, donor availability, profile management, or hospital contacts.',
                'How can I assist you with blood donation services today?'
            ]
        };

        this.init();
    }

    init() {
        this.createChatWidget();
        this.bindEvents();
    }

    createChatWidget() {
        const widget = document.createElement('div');
        widget.id = 'chat-assistant-widget';
        widget.innerHTML = `
            <div class="chat-toggle">
                <span class="chat-icon">💬</span>
            </div>
            <div class="chat-window">
                <div class="chat-header">
                    <span>LifeFlow Assistant</span>
                    <button class="chat-close">&times;</button>
                </div>
                <div class="chat-messages">
                    <div class="message bot-message">
                        <div class="message-content">
                            Hello! I'm your LifeFlow assistant. I can help you with questions about emergency blood requests, donor availability, profile management, and contact details. How can I assist you today?
                        </div>
                    </div>
                </div>
                <div class="chat-input">
                    <input type="text" placeholder="Type your question here..." id="chat-input-field">
                    <button id="chat-send-btn">Send</button>
                </div>
            </div>
        `;
        document.body.appendChild(widget);
    }

    bindEvents() {
        const toggle = document.querySelector('.chat-toggle');
        const close = document.querySelector('.chat-close');
        const sendBtn = document.getElementById('chat-send-btn');
        const inputField = document.getElementById('chat-input-field');

        toggle.addEventListener('click', () => this.toggleChat());
        close.addEventListener('click', () => this.toggleChat());
        sendBtn.addEventListener('click', () => this.sendMessage());
        inputField.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });
    }

    toggleChat() {
        const widget = document.getElementById('chat-assistant-widget');
        widget.classList.toggle('active');
    }

    sendMessage() {
        const inputField = document.getElementById('chat-input-field');
        const message = inputField.value.trim();

        if (!message) return;

        this.addMessage(message, 'user');
        inputField.value = '';

        setTimeout(() => {
            const response = this.generateResponse(message);
            this.addMessage(response, 'bot');
        }, 500);
    }

    addMessage(content, type) {
        const messagesContainer = document.querySelector('.chat-messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message`;
        messageDiv.innerHTML = `
            <div class="message-content">${content}</div>
        `;
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    generateResponse(message) {
        const lowerMessage = message.toLowerCase();

        // Check for keywords in the message
        for (const [keyword, responses] of Object.entries(this.responses)) {
            if (keyword !== 'default' && lowerMessage.includes(keyword)) {
                return responses[Math.floor(Math.random() * responses.length)];
            }
        }

        // Return default response if no keywords match
        return this.responses.default[Math.floor(Math.random() * this.responses.default.length)];
    }
}

// Initialize the chat assistant when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new ChatAssistant();
});
