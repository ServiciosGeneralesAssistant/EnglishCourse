// --- Pronunciacion (texto a voz) -------------------------------------
function speak(text) {
    if (!window.speechSynthesis) {
        alert("Tu navegador no soporta audio. Proba con Chrome o Edge.");
        return;
    }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = "en-US";
    utterance.rate = 0.92;
    const voices = window.speechSynthesis.getVoices();
    const englishVoice = voices.find((v) => v.lang && v.lang.startsWith("en"));
    if (englishVoice) {
        utterance.voice = englishVoice;
    }
    window.speechSynthesis.speak(utterance);
}

// --- Similitud de texto (para puntuar pronunciacion) ------------------
function normalize(text) {
    return text.toLowerCase().replace(/[^a-z0-9 ]/g, "").trim();
}

function levenshtein(a, b) {
    const matrix = [];
    for (let i = 0; i <= b.length; i++) {
        matrix[i] = [i];
    }
    for (let j = 0; j <= a.length; j++) {
        matrix[0][j] = j;
    }
    for (let i = 1; i <= b.length; i++) {
        for (let j = 1; j <= a.length; j++) {
            if (b.charAt(i - 1) === a.charAt(j - 1)) {
                matrix[i][j] = matrix[i - 1][j - 1];
            } else {
                matrix[i][j] = Math.min(
                    matrix[i - 1][j - 1] + 1,
                    matrix[i][j - 1] + 1,
                    matrix[i - 1][j] + 1
                );
            }
        }
    }
    return matrix[b.length][a.length];
}

function similarityScore(heard, target) {
    const a = normalize(heard);
    const b = normalize(target);
    if (!a || !b) return 0;
    const distance = levenshtein(a, b);
    const maxLen = Math.max(a.length, b.length);
    return Math.max(0, 1 - distance / maxLen);
}

// --- Reconocimiento de voz (practica de hablar) -----------------------
function startSpeaking(phraseId, targetText) {
    const statusEl = document.getElementById("speaking-status");
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        statusEl.textContent = "Tu navegador no soporta reconocimiento de voz. Proba con Chrome o Edge de escritorio.";
        return;
    }

    statusEl.textContent = "Escuchando... habla ahora.";
    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = function (event) {
        const heardText = event.results[0][0].transcript;
        const score = similarityScore(heardText, targetText);
        statusEl.textContent = "Procesando tu pronunciacion...";
        sendSpeakingResult(phraseId, heardText, score);
    };

    recognition.onerror = function (event) {
        statusEl.textContent = "No se pudo escuchar bien (" + event.error + "). Intenta de nuevo.";
    };

    recognition.start();
}

function sendSpeakingResult(phraseId, heardText, score) {
    const body = new URLSearchParams();
    body.set("phrase_id", phraseId);
    body.set("heard_text", heardText);
    body.set("score", score);

    fetch("/speaking/log", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: body.toString(),
    })
        .then((response) => response.text())
        .then((html) => {
            const container = document.getElementById("speaking-container");
            container.innerHTML = html;
            if (window.htmx) {
                window.htmx.process(container);
            }
        });
}
