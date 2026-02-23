$(document).ready(function() {
    // Fonction pour initialiser les paramètres avec la version stockée dans localStorage
    function initializeSettings() {
        const savedVersion = localStorage.getItem('themeVersion') || "light";
        const settings = new quixSettings({
            version: savedVersion,
            layout: "vertical",
            navheaderBg: "color_1",
            headerBg: "color_1",
            sidebarStyle: "full",
            sidebarBg: "color_1",
            sidebarPosition: "fixed",
            headerPosition: "fixed",
            containerLayout: "wide",
            direction: "ltr"
        });
        settings.manageVersion();
        updateThemeIcons(savedVersion);
        return settings;
    }

    // Met à jour l'état des icônes de thème en fonction de la version actuelle
    function updateThemeIcons(version) {
        if (version === "dark") {
            $('#dark-mode').addClass('selected');
            $('#light-mode').removeClass('selected');
        } else {
            $('#light-mode').addClass('selected');
            $('#dark-mode').removeClass('selected');
        }
    }

    // Initialisation des paramètres à partir de localStorage
    const settings = initializeSettings();

    // Gestionnaires d'événements pour les icônes de thème
    $('#light-mode').on('click', function() {
        settings.version = "light";
        settings.manageVersion();
        localStorage.setItem('themeVersion', 'light');
        updateThemeIcons('light');
    });

    $('#dark-mode').on('click', function() {
        settings.version = "dark";
        settings.manageVersion();
        localStorage.setItem('themeVersion', 'dark');
        updateThemeIcons('dark');
    });

    // Gestion du mode plein écran
    const fullscreenToggle = document.getElementById('fullscreen-toggle');
    const fullscreenIcon = document.getElementById('fullscreen-icon');

    // Mettre à jour l'icône de plein écran
    function updateFullscreenIcon() {
        if (document.fullscreenElement) {
            fullscreenIcon.classList.remove('fa-expand');
            fullscreenIcon.classList.add('fa-compress');
        } else {
            fullscreenIcon.classList.remove('fa-compress');
            fullscreenIcon.classList.add('fa-expand');
        }
    }

    // Bascule du mode plein écran
    fullscreenToggle.addEventListener('click', () => {
        if (!document.fullscreenElement) {
            document.documentElement.requestFullscreen();
            localStorage.setItem('fullscreen', 'true');
        } else {
            if (document.exitFullscreen) {
                document.exitFullscreen();
                localStorage.setItem('fullscreen', 'false');
            }
        }
        updateFullscreenIcon();
    });

    // Vérifiez l'état de plein écran au chargement de la page
    if (localStorage.getItem('fullscreen') === 'true') {
        document.documentElement.requestFullscreen().then(updateFullscreenIcon);
    }

    // Mettre à jour l'icône de plein écran lors de l'événement de changement de plein écran
    document.addEventListener('fullscreenchange', function() {
        updateFullscreenIcon();
    });

    // Appel initial pour mettre à jour l'icône de plein écran au chargement de la page
    updateFullscreenIcon();
});
