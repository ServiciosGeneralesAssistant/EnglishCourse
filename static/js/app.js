// --- Pronunciacion (texto a voz) -------------------------------------
// Chrome tiene dos bugs conocidos con speechSynthesis:
// 1) getVoices() devuelve [] hasta que dispara el evento "voiceschanged",
//    asi que cacheamos las voces apenas esten disponibles.
// 2) el motor de audio se "duerme" tras ~15s sin uso y el siguiente
//    speak() no suena; lo resolvemos con pausa/resume periodico.
let _cachedVoices = [];
function _loadVoices() {
    _cachedVoices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
}
if (window.speechSynthesis) {
    _loadVoices();
    window.speechSynthesis.onvoiceschanged = _loadVoices;
    setInterval(() => {
        if (window.speechSynthesis.speaking) {
            window.speechSynthesis.pause();
            window.speechSynthesis.resume();
        }
    }, 10000);
}

function speak(text) {
    if (!window.speechSynthesis) {
        alert("Tu navegador no soporta audio. Proba con Chrome o Edge.");
        return;
    }
    window.speechSynthesis.cancel();
    // pequeno delay: cancel() es asincrono, hablar de inmediato a veces
    // hace que el navegador se "coma" el audio nuevo.
    setTimeout(() => {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = "en-US";
        utterance.rate = 0.85;
        const voices = _cachedVoices.length ? _cachedVoices : window.speechSynthesis.getVoices();
        const englishVoice = voices.find((v) => v.lang && v.lang.startsWith("en"));
        if (englishVoice) {
            utterance.voice = englishVoice;
        }
        utterance.onerror = (event) => {
            console.error("Error de pronunciacion:", event.error);
        };
        window.speechSynthesis.speak(utterance);
    }, 60);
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

// --- Flashcards de vocabulario -----------------------------------------
let _flashDeck = [];
let _flashIndex = 0;
let _flashFlipped = false;

function initFlashcards(deck) {
    _flashDeck = deck || [];
    _flashIndex = 0;
    _flashFlipped = false;
    renderFlashcard();
}

function renderFlashcard() {
    if (!_flashDeck.length) return;
    const card = _flashDeck[_flashIndex];
    const counterEl = document.getElementById("flashcard-counter");
    const categoryEl = document.getElementById("flashcard-category");
    const mainEl = document.getElementById("flashcard-main");
    const subEl = document.getElementById("flashcard-sub");

    counterEl.textContent = (_flashIndex + 1) + " / " + _flashDeck.length;

    if (_flashFlipped) {
        categoryEl.textContent = "Espanol";
        mainEl.textContent = card.meaning_es;
        subEl.textContent = card.example_es;
    } else {
        categoryEl.textContent = card.category + (card.forms ? " (" + card.forms + ")" : "");
        mainEl.textContent = card.word;
        subEl.textContent = card.example_en;
    }
}

function flipFlashcard() {
    _flashFlipped = !_flashFlipped;
    renderFlashcard();
}

function speakFlashcardFront() {
    if (!_flashDeck.length) return;
    const card = _flashDeck[_flashIndex];
    speak(_flashFlipped ? card.example_en : card.word);
}

function nextFlashcard() {
    if (!_flashDeck.length) return;
    _flashIndex = (_flashIndex + 1) % _flashDeck.length;
    _flashFlipped = false;
    renderFlashcard();
}

function prevFlashcard() {
    if (!_flashDeck.length) return;
    _flashIndex = (_flashIndex - 1 + _flashDeck.length) % _flashDeck.length;
    _flashFlipped = false;
    renderFlashcard();
}

function shuffleFlashcards() {
    for (let i = _flashDeck.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [_flashDeck[i], _flashDeck[j]] = [_flashDeck[j], _flashDeck[i]];
    }
    _flashIndex = 0;
    _flashFlipped = false;
    renderFlashcard();
}

// --- Escritura: seleccion simple con correccion inmediata ---------------
function checkChoice(exerciseId, correctValue) {
    const selector = 'input[name="choice-' + exerciseId + '"]:checked';
    const selected = document.querySelector(selector);
    const feedbackEl = document.getElementById("feedback-" + exerciseId);

    if (!selected) {
        feedbackEl.textContent = "Elegi una opcion primero.";
        feedbackEl.className = "text-sm font-semibold mb-3 text-amber-600";
        return;
    }

    if (selected.value === correctValue) {
        feedbackEl.textContent = "Correcto!";
        feedbackEl.className = "text-sm font-semibold mb-3 text-emerald-600";
    } else {
        feedbackEl.textContent = "Incorrecto. La respuesta correcta es: " + correctValue;
        feedbackEl.className = "text-sm font-semibold mb-3 text-rose-600";
    }
}
