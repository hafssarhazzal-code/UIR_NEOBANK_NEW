// Scripts généraux pour UIR Neobank

$(document).ready(function() {
    // Initialisation des tooltips Bootstrap
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Gestion des messages flash
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

    // Validation des formulaires
    $('form').on('submit', function() {
        var submitBtn = $(this).find('button[type="submit"]');
        if (submitBtn.length > 0 && !submitBtn.prop('disabled')) {
            submitBtn.prop('disabled', true);
            submitBtn.html('<span class="spinner-border spinner-border-sm me-2" role="status"></span>Traitement...');
        }
    });

    // Formatage des montants
    $('input[type="number"]').on('blur', function() {
        var value = parseFloat($(this).val());
        if (!isNaN(value)) {
            $(this).val(value.toFixed(2));
        }
    });

    // Confirmation pour les actions critiques
    $('.btn-danger').on('click', function(e) {
        if (!confirm('Êtes-vous sûr de vouloir effectuer cette action ?')) {
            e.preventDefault();
        }
    });

    // Gestion des onglets
    $('.nav-tabs a').on('click', function(e) {
        e.preventDefault();
        $(this).tab('show');
    });

    // Auto-hide des dropdowns
    $('.dropdown').on('hide.bs.dropdown', function() {
        $(this).find('.dropdown-menu').first().stop(true, true).hide();
    });

    // Smooth scroll pour les ancres
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        var target = this.hash;
        var $target = $(target);
        $('html, body').animate({
            'scrollTop': $target.offset().top
        }, 800, 'swing');
    });

    // Gestion de la visibilité des mots de passe
    $('.password-toggle').on('click', function() {
        var input = $(this).closest('.input-group').find('input');
        var icon = $(this).find('i');
        
        if (input.attr('type') === 'password') {
            input.attr('type', 'text');
            icon.removeClass('fa-eye').addClass('fa-eye-slash');
        } else {
            input.attr('type', 'password');
            icon.removeClass('fa-eye-slash').addClass('fa-eye');
        }
    });

    // Formatage automatique des numéros de téléphone
    $('#telephone').on('input', function() {
        var value = $(this).val().replace(/\D/g, '');
        if (value.length > 0) {
            value = value.match(/.{1,2}/g).join(' ');
        }
        $(this).val(value);
    });

    // Validation en temps réel des emails
    $('#email').on('blur', function() {
        var email = $(this).val();
        var emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        
        if (email && !emailRegex.test(email)) {
            $(this).addClass('is-invalid');
            $(this).next('.invalid-feedback').remove();
            $(this).after('<div class="invalid-feedback">Veuillez entrer une adresse email valide.</div>');
        } else {
            $(this).removeClass('is-invalid');
            $(this).next('.invalid-feedback').remove();
        }
    });

    // Gestion des cartes de service
    $('.service-card').on('click', function() {
        $('.service-card').removeClass('border-primary');
        $(this).addClass('border-primary');
        
        var service = $(this).find('h6').text();
        $('#fournisseur').val(service.toLowerCase().replace(' ', '_'));
    });

    // Calcul automatique des frais de virement
    $('#montant').on('input', function() {
        var montant = parseFloat($(this).val()) || 0;
        var frais = montant > 0 ? 10 : 0; // Frais fixes de 10 MAD pour virement externe
        
        $('#frais').text(frais.toFixed(2) + ' MAD');
        $('#total').text((montant + frais).toFixed(2) + ' MAD');
    });

    // Animation des statistiques
    function animateValue(element, start, end, duration) {
        var range = end - start;
        var current = start;
        var increment = end > start ? 1 : -1;
        var stepTime = Math.abs(Math.floor(duration / range));
        var timer = setInterval(function() {
            current += increment;
            element.text(current);
            if (current == end) {
                clearInterval(timer);
            }
        }, stepTime);
    }

    // Animation au scroll
    $(window).on('scroll', function() {
        $('.fade-in').each(function() {
            var position = $(this).offset().top;
            var scrollPosition = $(window).scrollTop() + $(window).height();
            
            if (position < scrollPosition - 50) {
                $(this).addClass('visible');
            }
        });
    });

    // Initialisation des animations
    $(window).trigger('scroll');

    console.log('UIR Neobank - Scripts initialisés');
});

// Fonctions utilitaires
function formatMoney(amount) {
    return new Intl.NumberFormat('fr-MA', {
        style: 'currency',
        currency: 'MAD'
    }).format(amount);
}

function showLoading() {
    $('body').append(`
        <div id="loadingOverlay" style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(255,255,255,0.8);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 9999;
        ">
            <div class="text-center">
                <div class="loader"></div>
                <p class="mt-2">Chargement...</p>
            </div>
        </div>
    `);
}

function hideLoading() {
    $('#loadingOverlay').remove();
}

// Gestion des erreurs AJAX
$(document).ajaxError(function(event, jqxhr, settings, thrownError) {
    console.error('Erreur AJAX:', thrownError);
    alert('Une erreur est survenue. Veuillez réessayer.');
});