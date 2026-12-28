"""Dialogos cortos para practicar conversacion completa (lectura en voz
alta + shadowing). No usan el motor SRS: son para "oido" y fluidez,
no memorizacion de vocabulario puntual."""

CONVERSATIONS = [
    {
        "level": "A2",
        "title": "En la cafeteria",
        "lines": [
            {"speaker": "A", "en": "Hi, what can I get for you?", "es": "Hola, ¿qué te puedo servir?"},
            {"speaker": "B", "en": "I'd like a medium coffee, please.", "es": "Quisiera un café mediano, por favor."},
            {"speaker": "A", "en": "Sure, anything else?", "es": "Claro, ¿algo más?"},
            {"speaker": "B", "en": "Yes, can I also get a croissant?", "es": "Sí, ¿también me da un croissant?"},
            {"speaker": "A", "en": "Of course. That'll be five dollars.", "es": "Por supuesto. Son cinco dólares."},
            {"speaker": "B", "en": "Here you go. Thank you!", "es": "Aquí tiene. ¡Gracias!"},
        ],
    },
    {
        "level": "A2",
        "title": "Conociendo a alguien",
        "lines": [
            {"speaker": "A", "en": "Hi! I don't think we've met. I'm Laura.", "es": "¡Hola! Creo que no nos conocemos. Soy Laura."},
            {"speaker": "B", "en": "Nice to meet you, Laura. I'm Carlos.", "es": "Mucho gusto, Laura. Soy Carlos."},
            {"speaker": "A", "en": "Where are you from, Carlos?", "es": "¿De dónde eres, Carlos?"},
            {"speaker": "B", "en": "I'm from Colombia. What about you?", "es": "Soy de Colombia. ¿Y tú?"},
            {"speaker": "A", "en": "I'm from Chile. What do you do for a living?", "es": "Soy de Chile. ¿A qué te dedicas?"},
            {"speaker": "B", "en": "I work in logistics. It's a busy job!", "es": "Trabajo en logística. ¡Es un trabajo ocupado!"},
        ],
    },
    {
        "level": "B1",
        "title": "Dando una opinion",
        "lines": [
            {"speaker": "A", "en": "Have you seen the new policy at work?", "es": "¿Viste la nueva política en el trabajo?"},
            {"speaker": "B", "en": "Yeah, I have. Honestly, I don't think it's a good idea.", "es": "Sí, la vi. Honestamente, no creo que sea una buena idea."},
            {"speaker": "A", "en": "Why not? What do you think about remote work?", "es": "¿Por qué no? ¿Qué piensas sobre el trabajo remoto?"},
            {"speaker": "B", "en": "I think it should be optional, not mandatory.", "es": "Creo que debería ser opcional, no obligatorio."},
            {"speaker": "A", "en": "That's a fair point. I hadn't thought of it that way.", "es": "Es un buen punto. No lo había pensado así."},
            {"speaker": "B", "en": "I couldn't agree more with giving people a choice.", "es": "No podría estar más de acuerdo con darle a la gente una opción."},
        ],
    },
    {
        "level": "B1",
        "title": "Pidiendo consejo",
        "lines": [
            {"speaker": "A", "en": "I've been offered a new job, but I'm not sure.", "es": "Me ofrecieron un nuevo trabajo, pero no estoy seguro."},
            {"speaker": "B", "en": "What would you do if you took it?", "es": "¿Qué harías si lo aceptaras?"},
            {"speaker": "A", "en": "I'd have to move to another city.", "es": "Tendría que mudarme a otra ciudad."},
            {"speaker": "B", "en": "If I were in your shoes, I'd negotiate first.", "es": "Si estuviera en tu lugar, negociaría primero."},
            {"speaker": "A", "en": "You should see what they offer for relocation.", "es": "Deberías ver qué ofrecen para la reubicación."},
            {"speaker": "B", "en": "That's exactly what I was thinking.", "es": "Eso es exactamente lo que estaba pensando."},
        ],
    },
    {
        "level": "B2",
        "title": "Resolviendo un problema en el trabajo",
        "lines": [
            {"speaker": "A", "en": "We're in a bit of a bind with this deadline.", "es": "Estamos en un aprieto con esta fecha límite."},
            {"speaker": "B", "en": "What's holding us back exactly?", "es": "¿Qué nos está deteniendo exactamente?"},
            {"speaker": "A", "en": "The numbers from finance just don't add up.", "es": "Los números de finanzas simplemente no cuadran."},
            {"speaker": "B", "en": "Could you elaborate on that point?", "es": "¿Podrías profundizar en ese punto?"},
            {"speaker": "A", "en": "Sure, we need to iron out a few details first.", "es": "Claro, necesitamos resolver algunos detalles primero."},
            {"speaker": "B", "en": "Fair enough, let's schedule a call today.", "es": "Está bien, agendemos una llamada hoy."},
        ],
    },
    {
        "level": "B2",
        "title": "Debatiendo una decision",
        "lines": [
            {"speaker": "A", "en": "Isn't it a bit too risky to invest right now?", "es": "¿No es un poco demasiado arriesgado invertir ahora?"},
            {"speaker": "B", "en": "I wouldn't rule it out entirely, the market looks stable.", "es": "No lo descartaría por completo, el mercado se ve estable."},
            {"speaker": "A", "en": "What are the odds of it going well, honestly?", "es": "¿Qué probabilidades hay de que salga bien, honestamente?"},
            {"speaker": "B", "en": "Pretty good, I'm fully on the same page as the advisor.", "es": "Bastante buenas, estoy completamente de acuerdo con el asesor."},
            {"speaker": "A", "en": "That's not necessarily a guarantee though.", "es": "Eso no es necesariamente una garantía."},
            {"speaker": "B", "en": "True, but it goes without saying that waiting has risks too.", "es": "Cierto, pero es obvio que esperar también tiene riesgos."},
        ],
    },
]
