from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, CompteBancaire, Transaction, CarteBancaire, CINUpload

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'cin_number', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'cin_number')
    fieldsets = UserAdmin.fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('cin_number', 'date_naissance', 'telephone', 'adresse', 'ville', 'code_postal')
        }),
    )

@admin.register(CompteBancaire)
class CompteBancaireAdmin(admin.ModelAdmin):
    list_display = ('numero_compte', 'user', 'type_compte', 'solde', 'date_creation', 'actif')
    list_filter = ('type_compte', 'actif', 'date_creation')
    search_fields = ('numero_compte', 'user__username', 'user__email')
    readonly_fields = ('numero_compte', 'date_creation')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('reference', 'type_transaction', 'montant', 'compte_source', 'date_transaction', 'statut')
    list_filter = ('type_transaction', 'statut', 'date_transaction')
    search_fields = ('reference', 'compte_source__numero_compte', 'description')
    readonly_fields = ('reference', 'date_transaction')

@admin.register(CarteBancaire)
class CarteBancaireAdmin(admin.ModelAdmin):
    list_display = ('numero_carte', 'user', 'type_carte', 'date_expiration', 'active', 'statut')
    list_filter = ('type_carte', 'statut', 'active', 'date_creation')
    search_fields = ('numero_carte', 'user__username')

@admin.register(CINUpload)
class CINUploadAdmin(admin.ModelAdmin):
    list_display = ('user', 'uploaded_at')
    readonly_fields = ('uploaded_at',)