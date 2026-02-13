document.addEventListener('DOMContentLoaded', function() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
        alerts.forEach(function(alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    document.querySelectorAll('textarea.auto-resize').forEach(function(textarea) {
        textarea.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = (this.scrollHeight) + 'px';
        });
        textarea.style.height = 'auto';
        textarea.style.height = (textarea.scrollHeight) + 'px';
    });

    window.getLanguageName = function(code) {
        const languages = {
            'auto': 'Auto Detect',
            'en': 'English',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'zh': 'Chinese',
            'ja': 'Japanese',
            'ko': 'Korean',
            'ar': 'Arabic',
            'hi': 'Hindi'
        };
        return languages[code] || code;
    };

    window.copyToClipboard = function(text) {
        return navigator.clipboard.writeText(text).then(function() {
            return true;
        }, function() {
            return false;
        });
    };

    window.formatDate = function(dateString) {
        const date = new Date(dateString);
        return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
    };

    window.isSpeechRecognitionSupported = function() {
        return 'webkitSpeechRecognition' in window || 'SpeechRecognition' in window;
    };

    window.createSpeechRecognition = function() {
        if (window.isSpeechRecognitionSupported()) {
            return new (window.SpeechRecognition || window.webkitSpeechRecognition)();
        }
        return null;
    };

    function checkDarkMode() {
        if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
            document.documentElement.setAttribute('data-bs-theme', 'dark');
        } else {
            document.documentElement.setAttribute('data-bs-theme', 'dark');
        }
    }

    checkDarkMode();

    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', checkDarkMode);

    window.confirmAction = function(message, callback) {
        if (confirm(message)) {
            callback();
        }
    };

    window.validateForm = function(formElement) {
        if (!formElement.checkValidity()) {
            formElement.classList.add('was-validated');
            return false;
        }
        return true;
    };

    let sessionTimeout;

    function resetSessionTimeout() {
        clearTimeout(sessionTimeout);
        sessionTimeout = setTimeout(function() {
            const isLoggedIn = document.body.classList.contains('logged-in');
            if (isLoggedIn) {
                alert('Your session is about to expire due to inactivity. Please click OK to continue working.');
                fetch('/auth/keep-alive', { method: 'POST' });
            }
        }, 25 * 60 * 1000);
    }

    ['mousedown', 'keydown', 'touchstart', 'scroll'].forEach(function(event) {
        document.addEventListener(event, resetSessionTimeout, false);
    });

    resetSessionTimeout();

    const micButton = document.getElementById('micButton');
    let recognition;

    if (window.SpeechRecognition || window.webkitSpeechRecognition) {
        recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
        recognition.continuous = false;
        recognition.interimResults = false;

        recognition.onstart = function () {
            micButton.classList.add('listening');
        };

        recognition.onend = function () {
            micButton.classList.remove('listening');
        };

        recognition.onerror = function (event) {
            console.error('Speech recognition error:', event.error);
            micButton.classList.remove('listening');
        };

        micButton.addEventListener('mousedown', function () {
            recognition.start();
        });

        micButton.addEventListener('mouseup', function () {
            recognition.stop();
        });

        micButton.addEventListener('mouseleave', function () {
            if (micButton.classList.contains('listening')) {
                recognition.stop();
            }
        });
    } else {
        micButton.disabled = true;
        micButton.title = 'Speech recognition not supported in this browser';
    }
});

function sendMessage(message) {
    fetch('/chatbot/process', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            message: message,
            language: currentLanguage,
            session_id: sessionId
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return response.json();
    })
    .then(data => {
        if (data.error) {
            console.error('Error:', data.error);
            addSystemMessageToUI('An error occurred. Please try again.');
        } else {
            addMessageToUI(data.bot_response, false);
            if (autoplaySwitch.checked) {
                playBotResponse(data.bot_response);
            }
        }
    })
    .catch(error => {
        console.error('Error:', error);
        addSystemMessageToUI('Failed to communicate with the server. Please check your connection.');
    });
}
