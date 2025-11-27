from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class CustomUser(AbstractUser):
    cin_number = models.CharField(max_length=20, blank=True, null=True)
    date_naissance = models.DateField(null=True, blank=True)
    telephone = models.CharField(max_length=15, blank=True)
    adresse = models.TextField(blank=True)
    ville = models.CharField(max_length=100, blank=True)
    code_postal = models.CharField(max_length=10, blank=True)
    
    def __str__(self):
        return f"{self.username} - {self.email}"

class CINUpload(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='cin_uploads/')
    extracted_data = models.JSONField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"CIN Upload - {self.user.username}"

class CompteBancaire(models.Model):
    TYPES_COMPTE = [
        ('COURANT', 'Compte Courant'),
        ('EPARGNE', 'Compte Épargne'),
        ('ENTREPRISE', 'Compte Entreprise'),
    ]
    
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    numero_compte = models.CharField(max_length=20, unique=True, default=uuid.uuid4)
    type_compte = models.CharField(max_length=20, choices=TYPES_COMPTE, default='COURANT')
    solde = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    date_creation = models.DateTimeField(auto_now_add=True)
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.numero_compte} - {self.user.username}"

class Transaction(models.Model):
    TYPES_TRANSACTION = [
        ('VIREMENT', 'Virement'),
        ('DEPOT', 'Dépôt'),
        ('RETRAIT', 'Retrait'),
        ('PAIEMENT', 'Paiement'),
    ]
    
    STATUT_TRANSACTION = [
        ('REUSSIE', 'Réussie'),
        ('ECHOUEE', 'Échouée'),
        ('EN_ATTENTE', 'En attente'),
    ]
    
    compte_source = models.ForeignKey(CompteBancaire, on_delete=models.CASCADE, 
                                    related_name='transactions_sortantes')
    compte_destination = models.ForeignKey(CompteBancaire, on_delete=models.CASCADE, 
                                         related_name='transactions_entrantes', null=True, blank=True)
    type_transaction = models.CharField(max_length=20, choices=TYPES_TRANSACTION)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_transaction = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_TRANSACTION, default='REUSSIE')
    reference = models.CharField(max_length=50, unique=True, default=uuid.uuid4)
    
    def __str__(self):
        return f"{self.type_transaction} - {self.montant} - {self.reference}"

class CarteBancaire(models.Model):
    TYPES_CARTE = [
        ('VISA', 'Visa'),
        ('MASTERCARD', 'MasterCard'),
    ]
    
    STATUT_CARTE = [
        ('ACTIVE', 'Active'),
        ('BLOQUEE', 'Bloquée'),
        ('EXPIREE', 'Expirée'),
    ]
    
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    compte = models.ForeignKey(CompteBancaire, on_delete=models.CASCADE)
    type_carte = models.CharField(max_length=20, choices=TYPES_CARTE)
    numero_carte = models.CharField(max_length=16)
    date_expiration = models.DateField()
    cvv = models.CharField(max_length=3)
    active = models.BooleanField(default=True)
    statut = models.CharField(max_length=20, choices=STATUT_CARTE, default='ACTIVE')
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.type_carte} - {self.numero_carte[-4:]}"