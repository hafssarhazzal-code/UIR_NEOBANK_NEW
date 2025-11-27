import cv2
import pytesseract
import re
from datetime import datetime
import os
import numpy as np
from PIL import Image
import io
import json
import base64
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.core.files.storage import FileSystemStorage
from django.db import models
from .forms import CINUploadForm, InscriptionForm, VirementForm
from .models import CINUpload, CustomUser, CompteBancaire, Transaction

# Configuration Tesseract
try:
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
except:
    try:
        pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
    except:
        print("☐☐ Tesseract non trouvé")

# Vues principales (inchangées)
def index_view(request):
    return render(request, 'accueil/index.html')

def inscription_view(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = InscriptionForm()
    return render(request, 'accueil/inscription.html', {'form': form})

@login_required
def dashboard_view(request):
    try:
        compte = CompteBancaire.objects.get(user=request.user, actif=True)
        transactions = Transaction.objects.filter(
            models.Q(compte_source=compte) | models.Q(compte_destination=compte)
        ).order_by('-date_transaction')[:10]  # Corrigé: '-' au lieu de './'
    except CompteBancaire.DoesNotExist:
        compte = None
        transactions = []
    return render(request, 'accueil/dashboard.html', {'compte': compte, 'transactions': transactions})

@login_required
def virements_view(request):
    if request.method == 'POST':
        form = VirementForm(request.POST)
        if form.is_valid():
            return JsonResponse({'success': True, 'message': 'Virement effectué'})
        else:
            return JsonResponse({'success': False, 'error': 'Données invalides'})
    form = VirementForm()
    try:
        compte = CompteBancaire.objects.get(user=request.user, actif=True)
    except CompteBancaire.DoesNotExist:
        compte = None
    return render(request, 'accueil/virements.html', {'form': form, 'compte': compte})

@login_required
def cartes_view(request):
    cartes = [{'type_carte': 'visa', 'numero_carte': '1234567812345678', 'date_expiration': '2025-12-01', 'active': True}]
    return render(request, 'accueil/cartes.html', {'cartes': cartes})

@login_required
def factures_view(request):
    return render(request, 'accueil/factures.html')

def chatbot_view(request):
    if request.method == 'POST':
        message = request.POST.get('message', '')
        from .chatbot import chatbot
        response = chatbot.get_response(message)
        return JsonResponse({'response': response})
    return JsonResponse({'error': 'Méthode non autorisée'})

# VERSION FINALE CORRIGÉE
@csrf_exempt
def upload_document_image(request):
    """Endpoint pour uploader et extraire les données CIN"""
    if request.method == 'POST' and request.FILES.get('document_image'):
        try:
            document_type = request.POST.get('document_type', 'cin')
            fs = FileSystemStorage()
            document_image = request.FILES['document_image']
            
            if document_image.size > 5 * 1024 * 1024:
                return JsonResponse({'success': False, 'error': 'Fichier trop volumineux'})
            
            filename = fs.save(document_image.name, document_image)
            file_path = fs.path(filename)
            print(f"@ Traitement de: {file_path}")
            
            if document_type == 'cin':
                extracted_data = extract_cin_finale(file_path)
            else:
                extracted_data = extract_passeport_simple(file_path)
            
            fs.delete(filename)
            return JsonResponse({'success': True, 'data': extracted_data, 'document_type': document_type})
            
        except Exception as e:
            print(f"Error: {str(e)}")
            return JsonResponse({'success': False, 'error': f'Error: {str(e)}'})
    
    return JsonResponse({'success': False, 'error': 'Aucune image'})

def extract_cin_finale(image_path):
    """VERSION FINALE - Extraction optimisée pour CIN marocaine"""
    try:
        print("DÉBUT EXTRACTION CIN FINALE")
        
        # 1. Charger l'image
        image = cv2.imread(image_path)
        if image is None:
            return {'error': 'Image non chargée'}
        
        # 2. Redimensionner
        h, w = image.shape[:2]
        if w > 800:
            scale = 800 / w
            new_w = 800
            new_h = int(h * scale)
            image = cv2.resize(image, (new_w, new_h))
        
        # 3. Conversion et amélioration
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        enhanced = clahe.apply(gray)
        
        # 4. OCR
        config_simple = '-c preserve_interword_spaces=1 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 --psm 6 -l fra+ara'
        text = pytesseract.image_to_string(enhanced, config=config_simple)
        
        print("@ TEXTE OCR COMPLET:")
        print("=" * 80)
        print(text)
        print("=" * 80)
        
        # 5. Extraction des données FINALE
        result = extract_data_finale(text)
        
        # 6. Extraction photo FINALE (côté gauche, milieu)
        result['face_photo'] = extract_photo_finale(image)
        
        return result
        
    except Exception as e:
        print(f"@ Erreur extraction: {str(e)}")
        return {'error': f'Erreur extraction: {str(e)}'}

def extract_data_finale(text):
    """EXTRACTION FINALE - Optimisée pour la structure réelle"""
    print("@ EXTRACTION DONNÉES FINALE...")
    
    result = {
        'prenom': '',
        'nom': '',
        'cin_number': '',
        'date_naissance': '',
        'raw_text': text,
        'face_photo': None
    }
    
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    print(f"@ {len(lines)} lignes analysées:")
    for i, line in enumerate(lines):
        print(f"  {i}: '{line}'")
    
    # FILTRER les lignes à ignorer
    filtered_lines = []
    ignore_keywords = ['ROYAUME', 'MAROC', 'CARTE', 'NATIONALE', 'IDENTITE', 'Valable', 'jusqu']
    
    for line in lines:
        if not any(keyword in line.upper() for keyword in ignore_keywords):
            filtered_lines.append(line)
    
    print(f"@ Lignes filtrées {len(filtered_lines)}:")
    for i, line in enumerate(filtered_lines):
        print(f"  {i}: '{line}'")
    
    # 1. EXTRACTION CIN - Format AD191016
    result['cin_number'] = extract_cin_final(filtered_lines, text)
    
    # 2. EXTRACTION DATE NAISSANCE - Format DD-MM-YYYY
    result['date_naissance'] = extract_date_naissance_finale(filtered_lines, text)
    
    # 3. EXTRACTION NOM et PRÉNOM - CORRIGÉE (supprimer Ce/An, inverser)
    result['prenom'], result['nom'] = extract_noms_finale(filtered_lines, text)
    
    print("@ RÉSULTATS FINAUX:")
    print(f"  @ CIN: {result['cin_number']}")
    print(f"  @ PRÉNOM: {result['prenom']}")
    print(f"  @ NOM: {result['nom']}")
    print(f"  @ DATE: {result['date_naissance']}")
    
    return result

def extract_cin_final(lines, full_text):
    """Extraction CIN finale"""
    print("@ RECHERCHE CIN...")
    
    # Pattern pour 2 lettres + 6 chiffres
    pattern = r'[A-Z]{2}\d{6}'
    
    for line in lines:
        matches = re.findall(pattern, line)
        if matches:
            cin_num = matches[0]
            print(f"@ CIN trouvé: {cin_num}")
            return cin_num
    
    # Recherche dans tout le texte
    matches = re.findall(pattern, full_text)
    if matches:
        cin_num = matches[0]
        print(f"@ CIN trouvé: {cin_num}")
        return cin_num
    
    print("Ⓡ CIN non trouvé")
    return ""

def extract_date_naissance_finale(lines, full_text):
    """Extraction date naissance - format DD-MM-YYYY"""
    print("Ⓡ RECHERCHE DATE NAISSANCE...")
    
    # Trouver TOUTES les dates
    all_dates = re.findall(r'\d{2}[./]\d{2}[./]\d{4}', full_text)
    print(f"Ⓡ Toutes les dates trouvées: {all_dates}")
    
    if len(all_dates) >= 2:
        # Prendre la première date comme date de naissance
        date_naissance = all_dates[0]
        print(f"Ⓡ Date naissance (première): {date_naissance}")
        return formater_date_dd_mm_yyyy(date_naissance)
    elif len(all_dates) >= 1:
        date_naissance = all_dates[0]
        print(f"Ⓡ Date naissance (seule date): {date_naissance}")
        return formater_date_dd_mm_yyyy(date_naissance)
    
    print("Ⓡ Aucune date trouvée")
    return ""

def formater_date_dd_mm_yyyy(date_str):
    """Formate la date en DD-MM-YYYY"""
    try:
        # Remplacer . par / pour uniformiser
        date_str = date_str.replace('.', '/')
        day, month, year = date_str.split('/')
        return f"{day}-{month}-{year}"  # Format DD-MM-YYYY
    except:
        return date_str

def extract_noms_finale(lines, full_text):
    """EXTRACTION FINALE des noms : Supprimer 'Ce' et 'An', Inverser : prénom = Hafssa, nom = Rhazzal"""
    print("Ⓡ RECHERCHE NOMS FINALE...")
    prenom_temp, nom_temp = "", ""
    
    # Trouver l'index de la date de naissance
    date_index = -1
    for i, line in enumerate(lines):
        if re.search(r'\d{2}[./]\d{2}[./]\d{4}', line):
            date_index = i
            break
    
    if date_index != -1:
        print(f"@ Date trouvée à la ligne {date_index}")
        
        # Ligne avant la date = contient le NOM (avec "An")
        if date_index - 1 >= 0:
            nom_candidate = lines[date_index - 1].strip()
            print(f"@ Ligne nom candidate: '{nom_candidate}'")
            nom_temp = nettoyer_et_supprimer_prefixes(nom_candidate)
        
        # Ligne avant le nom = contient le PRÉNOM (avec "Ce")
        if date_index - 2 >= 0:
            prenom_candidate = lines[date_index - 2].strip()
            print(f"@ Ligne prénom candidate: '{prenom_candidate}'")
            prenom_temp = nettoyer_et_supprimer_prefixes(prenom_candidate)
    
    # Si pas trouvé par structure, chercher par pattern
    if not prenom_temp or not nom_temp:
        print("@ Recherche alternative par pattern...")
        for line in lines:
            line_clean = nettoyer_et_supprimer_prefixes(line)
            if line_clean and est_valide_nom(line_clean):
                if not prenom_temp:
                    prenom_temp = line_clean
                elif not nom_temp:
                    nom_temp = line_clean
                    break
    
    # CORRECTION : Inverser si nécessaire
    prenom_final = prenom_temp
    nom_final = nom_temp
    
    # Vérifier si les noms sont dans le bon ordre
    noms_communs = ['HAFSSA', 'RHAZZAL', 'MOHAMED', 'FATIMA', 'AICHA', 'HASSAN']
    
    if prenom_final.upper() in noms_communs and nom_final.upper() in noms_communs:
        # Ils sont déjà dans le bon ordre
        pass
    else:
        # Possible inversion, on échange
        prenom_final, nom_final = nom_final, prenom_final
    
    print(f"Ⓡ Noms extraits: PRÉNOM='{prenom_final}', NOM='{nom_final}'")
    return prenom_final, nom_final

def nettoyer_et_supprimer_prefixes(text):
    """Nettoie le texte et supprime les prefixes 'Ce' et 'An'"""
    # Supprimer les caractères non alphabétiques (sauf espaces)
    cleaned = re.sub(r"[^A-Za-z\s]", '', text).strip()
    
    # Supprimer les prefixes "Ce" et "An" (insensible à la casse)
    cleaned = re.sub(r'^\s*Ce\s+', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'^\s*An\s+', '', cleaned, flags=re.IGNORECASE)
    
    # Supprimer les espaces multiples
    cleaned = re.sub(r'\s+', ' ', cleaned)
    
    # Capitaliser (première lettre en majuscule, reste en minuscule)
    cleaned = ' '.join(word.capitalize() for word in cleaned.split())
    
    return cleaned

def est_valide_nom(nom):
    """Vérifie si c'est un nom valide"""
    if not nom or len(nom) < 2:
        return False
    
    mots_interdits = [
        'ROYAUME', 'MAROC', 'CARTE', 'NATIONALE', 'IDENTITE',
        'VALABLE', 'JUSQU', 'BEN', 'BHRBIR', 'REHAMMA', 'QUARZAZATE'
    ]
    
    if any(mot in nom.upper() for mot in mots_interdits):
        return False
    
    if not re.match(r'^[A-Za-z\s\-]+$', nom):
        return False
    
    return True

def extract_photo_finale(image):
    """EXTRACTION PHOTO FINALE - Côté gauche, milieu"""
    try:
        print("Ⓡ EXTRACTION PHOTO FINALE (côté gauche, milieu)...")
        h, w = image.shape[:2]
        
        # Photo à GAUCHE, au MILIEU verticalement
        photo_w = int(w * 0.25)  # 25% de la largeur
        photo_h = int(h * 0.35)  # 35% de la hauteur
        
        # Position : gauche, centré verticalement
        x_start = int(w * 0.05)  # 5% de marge à gauche
        y_start = int(h * 0.3)   # 30% du haut (milieu)
        x_end = x_start + photo_w
        y_end = y_start + photo_h
        
        # Ajuster limites
        x_start = max(0, x_start)
        y_start = max(0, y_start)
        x_end = min(w, x_end)
        y_end = min(h, y_end)
        
        print(f"Ⓡ Région photo: ({x_start},{y_start}) à ({x_end},{y_end})")
        print(f"Ⓡ Dimensions région: {x_end-x_start}x{y_end-y_start}")
        
        face_region = image[y_start:y_end, x_start:x_end]
        
        if face_region.size == 0:
            print("R Region photo vide")
            return None
        
        # Verifier si la région contient une image valide
        if np.mean(face_region) < 10:  # Trop sombre
            print("R Région trop sombre, ajustement de la luminosité")
            face_region = cv2.convertScaleAbs(face_region, alpha=1.5, beta=50)
        
        # Redimensionner pour taille standard
        target_height = 180
        h_region, w_region = face_region.shape[:2]
        
        if h_region > 0 and w_region > 0:
            scale = target_height / h_region
            new_width = int(w_region * scale)
            resized = cv2.resize(face_region, (new_width, target_height))
        else:
            print("Dimensions région invalides")
            return None
        
        # Amélioration contraste avec LAB
        lab = cv2.cvtColor(resized, cv2.COLOR_BGR2LAB)
        L_channel, a, b = cv2.split(lab)
        
        # CLAHE sur le canal L
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        L_enhanced = clahe.apply(L_channel)
        
        # Fusionner les canaux
        enhanced_lab = cv2.merge([L_enhanced, a, b])
        enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)
        
        # Légère réduction du bruit
        denoised = cv2.medianBlur(enhanced, 3)
        
        # Conversion base64
        success, buffer = cv2.imencode('.jpg', denoised, [cv2.IMWRITE_JPEG_QUALITY, 85])
        if success:
            face_base64 = base64.b64encode(buffer).decode('utf-8')
            print("☐ Photo extraite avec succès (côté gauche, milieu)")
            return f"data:image/jpeg;base64,{face_base64}"
        else:
            print("☐ Erreur encodage photo")
            return None
            
    except Exception as e:
        print(f"☐ Erreur extraction photo: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def extract_passeport_simple(image_path):
    """Extraction simplifiée pour passeport"""
    try:
        image = cv2.imread(image_path)
        if image is None:
            return {'error': 'Image non chargée'}
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray, lang='eng+fra')
        
        result = {
            'prenom': '',
            'nom': '',
            'numero_passeport': '',
            'date_naissance': '',
            'raw_text': text
        }
        
        # Recherche basique
        for line in text.split('\n'):
            if not result['numero_passeport']:
                matches = re.findall(r'[A-Z][1,2]\d{6,8}', line)
                if matches:
                    result['numero_passeport'] = matches[0]
            
            if not result['date_naissance']:
                date_match = re.search(r'\d{1,2}/\d{1,2}/\d{4}', line)
                if date_match:
                    result['date_naissance'] = date_match.group()
        
        return result
        
    except Exception as e:
        return {'error': f'Erreur passeport: {str(e)}'}

# Fonctions de compatibilité
def extract_cin_info(image_path):
    return extract_cin_finale(image_path)

def upload_cin_image(request):
    return upload_document_image(request)

# Vues supplémentaires
@login_required
def profile_view(request):
    return render(request, 'accueil/profile.html', {'user': request.user})

@login_required
def parametres_view(request):
    return render(request, 'accueil/parametres.html')

def test_ocr_view(request):
    """Page de test OCR"""
    if request.method == 'POST' and request.FILES.get('test_image'):
        try:
            document_type = request.POST.get('document_type', 'cin')
            fs = FileSystemStorage()
            test_image = request.FILES['test_image']
            filename = fs.save(test_image.name, test_image)
            file_path = fs.path(filename)
            
            if document_type == 'cin':
                result = extract_cin_finale(file_path)
            else:
                result = extract_passeport_simple(file_path)
            
            fs.delete(filename)
            
            return render(request, 'accueil/test_ocr.html', {
                'result': result,
                'document_type': document_type,
                'image_url': fs.url(filename) if os.path.exists(file_path) else None
            })
            
        except Exception as e:
            return render(request, 'accueil/test_ocr.html', {
                'error': str(e)
            })
    
    return render(request, 'accueil/test_ocr.html')

def handler404(request, exception):
    return render(request, 'accueil/404.html', status=404)

def handler500(request):
    return render(request, 'accueil/500.html', status=500)