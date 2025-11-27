import random
import re
from datetime import datetime

class ChatBot:
    def __init__(self):
        self.responses = {
            'salutation': [
                "Bonjour ! Comment puis-je vous aider aujourd'hui ?",
                "Salut ! Je suis là pour vous aider.",
                "Bonjour ! Que puis-je faire pour vous ?"
            ],
            'etat_compte': [
                "Pour consulter votre solde, veuillez vous rendre dans votre tableau de bord.",
                "Votre solde est disponible dans la section 'Tableau de bord'.",
                "Vous pouvez voir l'état de votre compte dans votre espace personnel."
            ],
            'virement': [
                "Pour effectuer un virement, allez dans la section 'Virements'.",
                "Les virements sont gérés dans l'onglet dédié aux opérations.",
                "Vous pouvez effectuer des virements depuis la page 'Virements'."
            ],
            'carte': [
                "La gestion des cartes se trouve dans la section 'Cartes'.",
                "Pour toute question sur votre carte, consultez l'onglet 'Cartes'.",
                "Les informations de votre carte sont disponibles dans votre espace."
            ],
            'probleme': [
                "Je suis désolé d'apprendre que vous rencontrez un problème. Notre service client peut vous aider au 0522-123456.",
                "Pour une assistance immédiate, contactez notre service client au 0522-123456.",
                "Notre équipe support peut vous aider. Appelez le 0522-123456."
            ],
            'heure': [
                f"Il est actuellement {datetime.now().strftime('%H:%M')}.",
                f"Nous sommes le {datetime.now().strftime('%d/%m/%Y')} et il est {datetime.now().strftime('%H:%M')}.",
            ],
            'default': [
                "Je n'ai pas bien compris. Pouvez-vous reformuler votre question ?",
                "Je suis désolé, je n'ai pas saisi votre demande.",
                "Pouvez-vous préciser votre question ?"
            ]
        }
        
        self.patterns = {
            'salutation': r'(bonjour|salut|coucou|hello|hey|bonsoir)',
            'etat_compte': r'(solde|compte|argent|montant|balance)',
            'virement': r'(virement|transfert|envoyer|payer)',
            'carte': r'(carte|cb|mastercard|visa|paiement)',
            'probleme': r'(problème|erreur|bug|marche pas|ne fonctionne pas|aide)',
            'heure': r'(heure|date|moment)'
        }
    
    def get_response(self, message):
        message = message.lower().strip()
        
        # Vérifier les patterns
        for intent, pattern in self.patterns.items():
            if re.search(pattern, message):
                return random.choice(self.responses[intent])
        
        # Réponse par défaut
        return random.choice(self.responses['default'])
    
    def get_welcome_message(self):
        return random.choice(self.responses['salutation'])

# Instance globale du chatbot
chatbot = ChatBot()