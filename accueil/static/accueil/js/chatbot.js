// Script pour le chatbot UIR Neobank

class ChatBot {
    constructor() {
        this.isOpen = false;
        this.init();
    }

    init() {
        this.bindEvents();
        this.loadChatHistory();
    }

    bindEvents() {
        // Bouton d'ouverture/fermeture
        $('#chatbot-button').on('click', () => this.toggleChat());
        $('#chatbot-close').on('click', () => this.toggleChat());

        // Envoi de message avec Enter
        $('#chatbot-input').on('keypress', (e) => {
            if (e.which === 13) {
                this.sendMessage();
            }
        });

        // Envoi de message avec le bouton
        $('#chatbot-send').on('click', () => this.sendMessage());
    }

    toggleChat() {
        const chatWindow = $('#chatbot-window');
        this.isOpen = !this.isOpen;

        if (this.isOpen) {
            chatWindow.removeClass('hidden');
            $('#chatbot-input').focus();
        } else {
            chatWindow.addClass('hidden');
        }
    }

    async sendMessage() {
        const input = $('#chatbot-input');
        const message = input.val().trim();

        if (!message) return;

        // Ajouter le message de l'utilisateur
        this.addMessage(message, 'user');
        input.val('');

        // Afficher l'indicateur de frappe
        this.showTypingIndicator();

        try {
            // Envoyer au backend
            const response = await $.ajax({
                url: '/api/chatbot/',
                type: 'POST',
                data: {
                    message: message,
                    csrfmiddlewaretoken: $('input[name=csrfmiddlewaretoken]').val()
                }
            });

            // Supprimer l'indicateur de frappe et ajouter la réponse
            this.hideTypingIndicator();
            this.addMessage(response.response, 'bot');

        } catch (error) {
            console.error('Erreur chatbot:', error);
            this.hideTypingIndicator();
            this.addMessage('Désolé, je rencontre un problème technique. Veuillez réessayer plus tard.', 'bot');
        }

        // Sauvegarder l'historique
        this.saveChatHistory();
    }

    addMessage(text, sender) {
        const messagesContainer = $('#chatbot-messages');
        const messageClass = sender === 'user' ? 'user-message' : 'bot-message';
        
        const messageHtml = `
            <div class="message ${messageClass}">
                ${this.formatMessage(text)}
            </div>
        `;

        messagesContainer.append(messageHtml);
        this.scrollToBottom();
    }

    formatMessage(text) {
        // Convertir les URLs en liens cliquables
        const urlRegex = /(https?:\/\/[^\s]+)/g;
        return text.replace(urlRegex, '<a href="$1" target="_blank">$1</a>');
    }

    showTypingIndicator() {
        const messagesContainer = $('#chatbot-messages');
        const typingHtml = `
            <div class="message bot-message typing-indicator">
                <div class="typing-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        `;

        messagesContainer.append(typingHtml);
        this.scrollToBottom();
    }

    hideTypingIndicator() {
        $('.typing-indicator').remove();
    }

    scrollToBottom() {
        const messagesContainer = $('#chatbot-messages');
        messagesContainer.scrollTop(messagesContainer[0].scrollHeight);
    }

    saveChatHistory() {
        const messages = [];
        $('#chatbot-messages .message').each(function() {
            if (!$(this).hasClass('typing-indicator')) {
                messages.push({
                    text: $(this).text(),
                    type: $(this).hasClass('user-message') ? 'user' : 'bot'
                });
            }
        });

        localStorage.setItem('uirneobank_chat_history', JSON.stringify(messages));
    }

    loadChatHistory() {
        const history = localStorage.getItem('uirneobank_chat_history');
        if (history) {
            const messages = JSON.parse(history);
            messages.forEach(msg => {
                this.addMessage(msg.text, msg.type);
            });
        }
    }

    clearChatHistory() {
        localStorage.removeItem('uirneobank_chat_history');
        $('#chatbot-messages').empty();
        this.addMessage('Bonjour ! Comment puis-je vous aider aujourd\'hui ?', 'bot');
    }
}

// Initialisation du chatbot quand la page est chargée
$(document).ready(function() {
    window.chatBot = new ChatBot();

    // Ajouter des styles pour l'indicateur de frappe
    $('<style>').text(`
        .typing-indicator {
            background: #f8f9fa !important;
            border: 1px solid #e3e6f0 !important;
        }
        .typing-dots {
            display: flex;
            gap: 4px;
        }
        .typing-dots span {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #6c757d;
            animation: typingAnimation 1.4s infinite ease-in-out;
        }
        .typing-dots span:nth-child(1) { animation-delay: -0.32s; }
        .typing-dots span:nth-child(2) { animation-delay: -0.16s; }
        @keyframes typingAnimation {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }
    `).appendTo('head');
});

// Commandes globales pour le développement
function clearChat() {
    if (window.chatBot) {
        window.chatBot.clearChatHistory();
    }
}

function testChatBot() {
    if (window.chatBot) {
        window.chatBot.addMessage('Ceci est un message de test!', 'user');
        setTimeout(() => {
            window.chatBot.addMessage('Ceci est une réponse de test!', 'bot');
        }, 1000);
    }
}