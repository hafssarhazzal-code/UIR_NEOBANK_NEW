from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, CompteBancaire, Transaction

class InscriptionForm(UserCreationForm):
    email = forms.EmailField(required=True)
    telephone = forms.CharField(max_length=15, required=True)
    adresse = forms.CharField(widget=forms.Textarea, required=True)
    ville = forms.CharField(max_length=100, required=True)
    code_postal = forms.CharField(max_length=10, required=True)
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'telephone', 
                 'adresse', 'ville', 'code_postal', 'password1', 'password2')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Créer un compte bancaire par défaut
            CompteBancaire.objects.create(user=user)
        return user

class CINUploadForm(forms.Form):
    document_image = forms.ImageField(
        label='Uploader votre CIN',
        help_text='Formats acceptés: JPG, PNG. Taille max: 5MB'
    )
    document_type = forms.ChoiceField(
        choices=[('cin', 'Carte Nationale'), ('passeport', 'Passeport')],
        initial='cin'
    )

class VirementForm(forms.ModelForm):
    compte_destinataire = forms.CharField(
        max_length=20,
        label='Numéro de compte destinataire',
        help_text='Entrez le numéro de compte du bénéficiaire'
    )
    montant = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01,
        label='Montant'
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3}),
        required=False,
        label='Description'
    )
    
    class Meta:
        model = Transaction
        fields = ['compte_destinataire', 'montant', 'description']
    
    def clean_montant(self):
        montant = self.cleaned_data['montant']
        if montant <= 0:
            raise forms.ValidationError("Le montant doit être positif.")
        return montant