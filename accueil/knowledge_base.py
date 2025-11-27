"""
Base de connaissances pour le chatbot UIR Neobank
Contient les réponses pré-définies et la logique de réponse
"""

class UIRKnowledgeBase:
    def __init__(self):
        self.knowledge = {
            'greetings': {
                'patterns': ['bonjour', 'salut', 'hello', 'coucou', 'bonsoir', 'hey'],
                'responses': [
                    "👋 Bonjour ! Je suis l'assistant virtuel de UIR Neobank. Comment puis-je vous aider aujourd'hui ?",
                    "👋 Salut ! Ravie de vous rencontrer. Que puis-je faire pour vous ?",
                    "👋 Bonjour ! Bienvenue à UIR Neobank. Comment vous assistez-je ?"
                ]
            },
            'help': {
                'patterns': ['aide', 'help', 'assistance', 'que peux-tu faire', 'fonctionnalités'],
                'responses': [
                    "Je peux vous aider avec :\n• La gestion de vos comptes 📊\n• Les virements et transferts 💸\n• Les cartes bancaires 💳\n• Le paiement de factures 🧾\n• Les questions techniques 🔧\n\nQue souhaitez-vous savoir ?",
                    "Voici mes domaines d'expertise : comptes bancaires, virements, cartes, factures, et support technique. Sur quel sujet avez-vous besoin d'aide ?",
                    "En tant qu'assistant UIR Neobank, je peux vous aider pour toutes vos opérations bancaires. Dites-moi ce qui vous préoccupe !"
                ]
            },
            'balance': {
                'patterns': ['solde', 'argent', 'compte', 'balance', 'combien j ai', 'montant'],
                'responses': [
                    "💰 Pour consulter votre solde, rendez-vous dans la section 'Tableau de Bord' de votre espace client. Vous y verrez votre solde en temps réel ainsi que vos dernières transactions.",
                    "💳 Votre solde est disponible dans votre tableau de bord après connexion. Vous pouvez aussi consulter l'historique détaillé de vos transactions.",
                    "📊 Accédez à votre tableau de bord pour voir votre solde actuel. Besoin d'aide pour naviguer ?"
                ]
            },
            'transfer': {
                'patterns': ['virement', 'transfert', 'envoyer argent', 'envoyer de l argent', 'transférer'],
                'responses': [
                    "💸 Pour effectuer un virement :\n1. Allez dans 'Virements'\n2. Saisissez le numéro de compte du destinataire\n3. Entrez le montant\n4. Ajoutez une description (optionnel)\n5. Confirmez l'opération\n\nVous avez besoin d'aide pour un virement spécifique ?",
                    "🔄 Les virements s'effectuent dans la section dédiée. Vous aurez besoin du numéro de compte du bénéficiaire. Les virements entre comptes UIR sont instantanés !",
                    "📤 Virements → Saisir compte destinataire → Montant → Confirmer. Pensez à vérifier le numéro de compte avant validation."
                ]
            },
            'cards': {
                'patterns': ['carte', 'cb', 'mastercard', 'visa', 'carte bancaire', 'carte bleue'],
                'responses': [
                    "💳 Gérez vos cartes dans 'Mes Cartes'. Vous pouvez :\n• Voir le statut de vos cartes\n• Consulter les détails\n• Signaler une perte/vol\n• Activer/désactiver vos cartes\n\nQue souhaitez-vous savoir sur vos cartes ?",
                    "🛡️ Section 'Mes Cartes' pour consulter et gérer vos cartes bancaires. La sécurité est notre priorité !",
                    "📋 Toutes vos cartes sont listées dans la section Mes Cartes. Vous y trouverez numéros, dates d'expiration et statuts."
                ]
            },
            'bills': {
                'patterns': ['facture', 'paiement', 'payer', 'régler', 'factures', 'électricité', 'eau', 'internet'],
                'responses': [
                    "🧾 Payez vos factures dans la section 'Factures' :\n• Électricité ⚡\n• Eau 💧\n• Internet 📶\n• Autres services\n\nLe paiement des frais de scolarité UIR sera disponible prochainement !",
                    "💵 Accédez à Factures pour régler vos factures de services. Simple, rapide et sécurisé !",
                    "📄 Section Factures pour le paiement de toutes vos factures. Un historique de vos paiements est disponible."
                ]
            },
            'problems': {
                'patterns': ['problème', 'bug', 'erreur', 'marche pas', 'ne fonctionne pas', 'difficulté', 'souci'],
                'responses': [
                    "🔧 Désolé que vous rencontriez un problème. Notre service client est disponible 24h/24 au 📞 **0520-000-000** pour une assistance immédiate.",
                    "⚠️ Pour résoudre votre problème rapidement, contactez notre support au **0520-000-000**. Nous sommes là pour vous aider !",
                    "📞 Notre équipe technique peut vous aider. Appelez le **0520-000-000** pour une assistance personnalisée."
                ]
            },
            'contact': {
                'patterns': ['contact', 'téléphone', 'email', 'appeler', 'support', 'service client'],
                'responses': [
                    "📞 **Service client : 0520-000-000**\n📧 **Email : support@uirneobank.ma**\n🕒 **24h/24, 7j/7**\n🏢 **Université Internationale de Rabat**",
                    "📍 Contactez-nous :\n• Téléphone : 0520-000-000\n• Email : support@uirneobank.ma\n• Disponible 24h/24",
                    "👥 Notre service client dédié :\n📞 0520-000-000\n✉️ support@uirneobank.ma\n⏰ 24h/24"
                ]
            },
            'account_opening': {
                'patterns': ['ouvrir compte', 'créer compte', 'inscription', 'devenir client', 'nouveau compte'],
                'responses': [
                    "🎓 Pour ouvrir un compte UIR Neobank :\n1. Remplissez le formulaire d'inscription en ligne\n2. Téléchargez votre CIN pour vérification automatique\n3. Validez votre email et téléphone\n4. Votre compte est activé immédiatement !\n\n💡 Spécial communauté UIR : compte sans frais, carte étudiante avantageuse !",
                    "📝 L'ouverture de compte se fait entièrement en ligne. Il vous faut juste votre CIN. Compte activé en quelques minutes !",
                    "🚀 Créez votre compte en 3 étapes : inscription → vérification CIN → activation. Profitez des avantages UIR !"
                ]
            },
            'fees': {
                'patterns': ['frais', 'tarifs', 'coûts', 'commission', 'gratuit', 'payant'],
                'responses': [
                    "💰 **Avantages UIR Neobank :**\n• Aucun frais de tenue de compte 🆓\n• Virements internes gratuits 🆓\n• Carte étudiante : 50 DH/an 💳\n• Retraits dans tous les DAB : 2 DH 🏧\n• Assistance 24h/24 incluse 🛡️",
                    "🎯 Spécial communauté UIR :\n✓ Compte sans frais de tenue\n✓ Carte première année gratuite\n✓ Virements UIR gratuits\n✓ Tarifs préférentiels",
                    "📊 Nos tarifs avantageux :\n• Tenue de compte : 0 DH\n• Virements UIR : 0 DH\n• Carte étudiante : 50 DH/an\n• Retraits : 2 DH\n• Support : inclus"
                ]
            },
            'security': {
                'patterns': ['sécurité', 'sécurisé', 'protection', 'données', 'confidentiel', 'piratage'],
                'responses': [
                    "🛡️ **Sécurité maximale chez UIR Neobank :**\n• Authentification à deux facteurs\n• Vérification des transactions\n• Alertes SMS en temps réel\n• Chiffrement bancaire de niveau militaire\n• Surveillance 24h/24\n\nVos données sont en sécurité avec nous !",
                    "🔒 Nous protégeons vos données avec :\n• Chiffrement AES-256\n• 2FA obligatoire\n• Surveillance des fraudes\n• Conformité RGPD\n• Audit de sécurité régulier",
                    "✅ Votre sécurité est notre priorité :\n• Transactions surveillées 24h/24\n• Données chiffrées\n• Alertes immédiates\n• Support dédié"
                ]
            },
            'thanks': {
                'patterns': ['merci', 'thanks', 'remercie', 'super', 'parfait', 'génial'],
                'responses': [
                    "😊 Je vous en prie ! N'hésitez pas si vous avez d'autres questions. Bonne journée avec UIR Neobank !",
                    "🌟 De rien ! C'est un plaisir de vous aider. Revenez vers moi quand vous voulez !",
                    "🤝 Avec plaisir ! N'hésitez pas à me solliciter à nouveau. Bonne continuation !"
                ]
            },
            'goodbye': {
                'patterns': ['au revoir', 'bye', 'à plus', 'ciao', 'adieu', 'quit', 'stop'],
                'responses': [
                    "👋 Au revoir ! N'hésitez pas à revenir si vous avez besoin d'aide. Bonne journée !",
                    "😊 À bientôt ! Notre service client reste disponible 24h/24 au 0520-000-000 si besoin.",
                    "🌟 Bonne continuation ! N'oubliez pas que je suis là pour vous aider à tout moment."
                ]
            }
        }
        
        # Questions fréquentes spécifiques
        self.faq = {
            'delai_virement': "Les virements entre comptes UIR sont instantanés. Les virements vers d'autres banques prennent 1 à 2 jours ouvrés.",
            'carte_perdue': "En cas de perte ou vol, contactez immédiatement le 0520-000-000 pour bloquer votre carte. Une nouvelle carte vous sera envoyée sous 3-5 jours.",
            'mot_de_passe_oublie': "Utilisez la fonction 'Mot de passe oublié' sur la page de connexion. Un lien de réinitialisation vous sera envoyé par email.",
            'plafonds': "Plafonds par défaut : Retrait = 2000 DH/jour, Paiement = 5000 DH/jour. Modifiable dans vos paramètres.",
            'frais_scolarite': "Le paiement des frais de scolarité UIR sera disponible prochainement. Restez connectés !"
        }

    def find_response(self, user_message):
        """
        Trouve la réponse la plus appropriée pour un message utilisateur
        """
        user_message_lower = user_message.lower()
        
        # Chercher dans les catégories de connaissances
        for category, data in self.knowledge.items():
            for pattern in data['patterns']:
                if pattern in user_message_lower:
                    import random
                    return random.choice(data['responses'])
        
        # Chercher dans les FAQ spécifiques
        for faq_key, faq_response in self.faq.items():
            if faq_key in user_message_lower:
                return faq_response
        
        # Réponse par défaut
        return self.get_default_response()

    def get_default_response(self):
        """
        Retourne une réponse par défaut intelligente
        """
        default_responses = [
            "Je comprends que vous avez une question. En tant qu'assistant UIR Neobank, je peux vous aider avec les comptes, virements, cartes, factures et questions techniques. Pouvez-vous reformuler ou contacter notre service client au 📞 0520-000-000 pour une assistance immédiate ?",
            "Je ne suis pas sûr de comprendre votre demande. Je peux vous aider pour : l'ouverture de compte, les virements, la gestion de cartes, le paiement de factures. Sinon, notre service client au 📞 0520-000-000 pourra vous assister !",
            "Désolé, je n'ai pas saisi votre question. Je suis spécialisé dans l'assistance bancaire UIR Neobank. Pour toute question complexe, n'hésitez pas à appeler le 📞 0520-000-000."
        ]
        import random
        return random.choice(default_responses)

    def get_suggested_questions(self):
        """
        Retourne des questions suggérées pour guider l'utilisateur
        """
        return [
            "Comment ouvrir un compte ?",
            "Quels sont les frais ?", 
            "Comment faire un virement ?",
            "Ma carte ne fonctionne pas",
            "Contacter le service client"
        ]

# Instance globale de la base de connaissances
knowledge_base = UIRKnowledgeBase()