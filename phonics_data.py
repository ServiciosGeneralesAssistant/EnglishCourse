"""Seccion de fonetica: antes de aprender frases, aprender a producir los
sonidos del ingles. No usa el sistema de repeticion espaciada (no son
"frases que dominar"), es una referencia + practica de pronunciacion que
el usuario puede repasar en cualquier momento.

Orden pedagogico (de mas basico a mas fino), como se ensena a leer:
1. VOWELS   -> el sonido puro de cada vocal (corto y largo)
2. ALPHABET -> el nombre de cada letra del abecedario
3. SYLLABLES -> silabario consonante+vocal (ba, be, bi, bo, bu...), igual
   a como se ensena a leer en espanol, para practicar "unir sonidos"
4. DIPHTHONGS -> combinaciones de 2 vocales juntas, agrupadas por la
   primera vocal (ai, au, ea, ee, oa, ou...). Se marca si forman un
   diptongo (un solo sonido, una silaba, ej. 'rain') o si en algunas
   palabras se separan en hiato (dos silabas, ej. 'create' = cre-ate)
5. SOUNDS   -> sonidos dificiles especificos para hispanohablantes
"""

VOWELS = [
    {"letter": "A a", "short_word": "cat", "short_desc": "sonido corto: como una 'a' abierta, entre 'a' y 'e' en espanol", "long_word": "cake", "long_desc": "sonido largo: dice su propio nombre, 'ei'"},
    {"letter": "E e", "short_word": "bed", "short_desc": "sonido corto: como la 'e' en espanol pero mas relajada", "long_word": "me", "long_desc": "sonido largo: suena como 'i' en espanol"},
    {"letter": "I i", "short_word": "sit", "short_desc": "sonido corto: una 'i' muy relajada, casi entre 'i' y 'e'", "long_word": "like", "long_desc": "sonido largo: dice su propio nombre, 'ai'"},
    {"letter": "O o", "short_word": "hot", "short_desc": "sonido corto: una 'a' abierta, como bostezando", "long_word": "go", "long_desc": "sonido largo: dice su propio nombre, 'ou'"},
    {"letter": "U u", "short_word": "cup", "short_desc": "sonido corto: una 'a' muy relajada, como un gruñido breve", "long_word": "music", "long_desc": "sonido largo: suena 'iu', como 'you'"},
]

ALPHABET = [
    {"title": "A a", "explanation": "El nombre de la letra suena como 'ei' (como en la palabra 'rey' pero mas cerrado). Como sonido dentro de palabras, puede ser 'a' corta, 'ei' larga, o 'a' abierta.", "example_words": ["apple", "cake", "father"], "tip": ""},
    {"title": "B b", "explanation": "El nombre de la letra suena como 'bi'. El sonido es igual que la B en espanol.", "example_words": ["book", "ball", "blue"], "tip": ""},
    {"title": "C c", "explanation": "El nombre de la letra suena como 'si'. El sonido puede ser 'k' (como en 'cat') o 's' (como en 'city').", "example_words": ["cat", "city", "car"], "tip": ""},
    {"title": "D d", "explanation": "El nombre de la letra suena como 'di'. El sonido es igual que la D en espanol.", "example_words": ["dog", "day", "door"], "tip": ""},
    {"title": "E e", "explanation": "El nombre de la letra suena como 'i' (como en 'ver'). Dentro de palabras puede sonar 'e' corta o 'i' larga.", "example_words": ["bed", "me", "like"], "tip": "la 'e' al final de palabra casi nunca se pronuncia, solo alarga la vocal anterior (ej: 'like')"},
    {"title": "F f", "explanation": "El nombre de la letra suena como 'ef'. El sonido es igual que la F en espanol.", "example_words": ["fish", "fun", "family"], "tip": ""},
    {"title": "G g", "explanation": "El nombre de la letra suena como 'yi'. El sonido puede ser 'g' dura (como en 'go') o 'y/dj' suave (como en 'giant').", "example_words": ["go", "giant", "game"], "tip": ""},
    {"title": "H h", "explanation": "El nombre de la letra suena como 'eich'. El sonido es un soplido de aire, no existe igual en espanol (en espanol la H es muda).", "example_words": ["house", "hello", "happy"], "tip": "no te saltes la H, hay que soplar aire al decirla"},
    {"title": "I i", "explanation": "El nombre de la letra suena como 'ai'. Dentro de palabras puede sonar 'i' corta (sit) o 'ai' larga (like).", "example_words": ["sit", "like", "nice"], "tip": ""},
    {"title": "J j", "explanation": "El nombre de la letra suena como 'yei'. El sonido es como la 'y' fuerte argentina o la 'dy' en 'adyacente'.", "example_words": ["juice", "job", "June"], "tip": ""},
    {"title": "K k", "explanation": "El nombre de la letra suena como 'kei'. El sonido es igual que la K en espanol.", "example_words": ["kite", "key", "kitchen"], "tip": ""},
    {"title": "L l", "explanation": "El nombre de la letra suena como 'el'. El sonido es igual que la L en espanol.", "example_words": ["love", "light", "look"], "tip": ""},
    {"title": "M m", "explanation": "El nombre de la letra suena como 'em'. El sonido es igual que la M en espanol.", "example_words": ["mother", "music", "moon"], "tip": ""},
    {"title": "N n", "explanation": "El nombre de la letra suena como 'en'. El sonido es igual que la N en espanol.", "example_words": ["nice", "night", "name"], "tip": ""},
    {"title": "O o", "explanation": "El nombre de la letra suena como 'ou'. Dentro de palabras puede sonar 'a' abierta (hot) o 'ou' (go).", "example_words": ["hot", "go", "no"], "tip": ""},
    {"title": "P p", "explanation": "El nombre de la letra suena como 'pi'. El sonido es como la P en espanol, pero con un pequeno soplido de aire extra.", "example_words": ["park", "pen", "people"], "tip": ""},
    {"title": "Q q", "explanation": "El nombre de la letra suena como 'kiu'. Casi siempre va seguida de 'u' y suena 'kw'.", "example_words": ["queen", "question", "quick"], "tip": ""},
    {"title": "R r", "explanation": "El nombre de la letra suena como 'ar'. El sonido NO se enrolla la lengua como en espanol: la lengua no toca el paladar, queda flotando.", "example_words": ["red", "rain", "right"], "tip": "es uno de los sonidos mas dificiles para hispanohablantes, practicalo despacio"},
    {"title": "S s", "explanation": "El nombre de la letra suena como 'es'. El sonido puede ser 's' (sun) o 'z' (rose).", "example_words": ["sun", "rose", "sister"], "tip": ""},
    {"title": "T t", "explanation": "El nombre de la letra suena como 'ti'. El sonido es como la T en espanol, con un pequeno soplido de aire extra.", "example_words": ["table", "time", "ten"], "tip": ""},
    {"title": "U u", "explanation": "El nombre de la letra suena como 'iu'. Dentro de palabras puede sonar 'a' corta (cup) o 'iu' (music).", "example_words": ["cup", "music", "under"], "tip": ""},
    {"title": "V v", "explanation": "El nombre de la letra suena como 'vi'. El sonido se hace con el labio inferior tocando los dientes superiores, es distinto de la B.", "example_words": ["voice", "very", "van"], "tip": "en espanol B y V suenan igual, en ingles son sonidos diferentes"},
    {"title": "W w", "explanation": "El nombre de la letra suena como 'dabliu'. El sonido se hace redondeando los labios como para silbar.", "example_words": ["water", "west", "woman"], "tip": ""},
    {"title": "X x", "explanation": "El nombre de la letra suena como 'eks'. El sonido es 'ks'.", "example_words": ["box", "fox", "taxi"], "tip": ""},
    {"title": "Y y", "explanation": "El nombre de la letra suena como 'uai'. El sonido puede ser 'y' (yes) o 'ai' (my).", "example_words": ["yes", "my", "yellow"], "tip": ""},
    {"title": "Z z", "explanation": "El nombre de la letra suena 'zi' en ingles americano. El sonido es una S vibrada (como un zumbido).", "example_words": ["zoo", "zero", "lazy"], "tip": ""},
]

# Silabario consonante+vocal, igual al metodo con que se ensena a leer en
# espanol (ba be bi bo bu / ca ce ci co cu...), adaptado a sonidos ingleses.
# Se genera la grilla a partir de esta tabla para no repetir estructura
# (DRY): una palabra de ejemplo en ingles por cada combinacion consonante+vocal.
_SYLLABLE_EXAMPLES = {
    "b": {"a": "bag", "e": "bed", "i": "big", "o": "box", "u": "bus"},
    "c": {"a": "cat", "e": "cent", "i": "city", "o": "cot", "u": "cup"},
    "d": {"a": "dad", "e": "desk", "i": "dig", "o": "dog", "u": "duck"},
    "f": {"a": "fan", "e": "fed", "i": "fish", "o": "fox", "u": "fun"},
    "g": {"a": "gas", "e": "get", "i": "gift", "o": "got", "u": "gum"},
    "h": {"a": "hat", "e": "hen", "i": "him", "o": "hot", "u": "hug"},
    "j": {"a": "jam", "e": "jet", "i": "jig", "o": "job", "u": "jug"},
    "l": {"a": "lap", "e": "leg", "i": "lip", "o": "log", "u": "lunch"},
    "m": {"a": "map", "e": "men", "i": "milk", "o": "mom", "u": "mud"},
    "n": {"a": "nap", "e": "net", "i": "nib", "o": "not", "u": "nut"},
    "p": {"a": "pan", "e": "pen", "i": "pig", "o": "pot", "u": "pup"},
    "r": {"a": "rat", "e": "red", "i": "rib", "o": "rob", "u": "run"},
    "s": {"a": "sad", "e": "set", "i": "sit", "o": "sob", "u": "sun"},
    "t": {"a": "tap", "e": "ten", "i": "tip", "o": "top", "u": "tub"},
    "v": {"a": "van", "e": "vet", "i": "vivid", "o": "volt", "u": "vulture"},
    "w": {"a": "wag", "e": "wet", "i": "win", "o": "wok", "u": "won"},
    "z": {"a": "zap", "e": "zebra", "i": "zip", "o": "zone", "u": "zoom"},
}
_VOWEL_ORDER = ["a", "e", "i", "o", "u"]


def _build_syllable_rows() -> list[dict]:
    """Arma la grilla del silabario: una fila por consonante, con las 5
    combinaciones consonante+vocal y su palabra de ejemplo."""
    rows = []
    for consonant, examples in _SYLLABLE_EXAMPLES.items():
        rows.append({
            "consonant": consonant,
            "blends": [
                {"syllable": f"{consonant}{vowel}", "example_word": examples[vowel]}
                for vowel in _VOWEL_ORDER
            ],
        })
    return rows


SYLLABLES = _build_syllable_rows()

# Diptongos e hiatos: combinaciones de 2 vocales juntas, agrupadas por la
# primera vocal de la combinacion (asi se responde "para la letra A, que
# combinaciones existen y como suenan"). En ingles, la mayoria de estas
# combinaciones forman un DIPTONGO (un solo sonido deslizante, una sola
# silaba). Algunas, en ciertas palabras especificas, se separan en HIATO
# (dos vocales en silabas distintas) -- esos casos se marcan aparte con
# un ejemplo, para que quede claro que es la excepcion, no la regla.
DIPHTHONGS = [
    {
        "vowel": "A",
        "combos": [
            {"combo": "ai", "sound": "diptongo 'ei', como la 'ei' de 'reina' en espanol", "examples": ["rain", "wait", "mail"], "hiato_example": ""},
            {"combo": "ay", "sound": "diptongo 'ei', igual que 'ai' pero al final de palabra", "examples": ["day", "play", "say"], "hiato_example": ""},
            {"combo": "au", "sound": "diptongo 'o' abierta y larga, como bostezando", "examples": ["author", "because", "caught"], "hiato_example": ""},
            {"combo": "aw", "sound": "diptongo 'o' abierta y larga, igual que 'au'", "examples": ["saw", "draw", "law"], "hiato_example": ""},
        ],
    },
    {
        "vowel": "E",
        "combos": [
            {"combo": "ea", "sound": "normalmente diptongo 'i' larga, a veces 'e' corta", "examples": ["tea", "read", "bread"], "hiato_example": "create (cre-ate, dos silabas separadas)"},
            {"combo": "ee", "sound": "diptongo 'i' larga y sostenida", "examples": ["see", "tree", "sheep"], "hiato_example": ""},
            {"combo": "ei", "sound": "normalmente diptongo 'ei', a veces 'i' larga", "examples": ["eight", "receive", "their"], "hiato_example": ""},
            {"combo": "ey", "sound": "diptongo 'ei', como en 'they'", "examples": ["they", "grey", "hey"], "hiato_example": ""},
            {"combo": "ew", "sound": "diptongo 'iu', como en 'you'", "examples": ["new", "few", "grew"], "hiato_example": ""},
        ],
    },
    {
        "vowel": "I",
        "combos": [
            {"combo": "ie", "sound": "normalmente diptongo 'i' larga o 'ai'", "examples": ["piece", "pie", "friend"], "hiato_example": "science (sci-ence, dos silabas separadas)"},
            {"combo": "igh", "sound": "diptongo 'ai', como en 'light'", "examples": ["light", "night", "high"], "hiato_example": ""},
        ],
    },
    {
        "vowel": "O",
        "combos": [
            {"combo": "oa", "sound": "normalmente diptongo 'ou' larga", "examples": ["boat", "road", "coach"], "hiato_example": "poem (po-em, dos silabas separadas)"},
            {"combo": "oi", "sound": "diptongo 'oi', como en 'coin'", "examples": ["coin", "voice", "point"], "hiato_example": ""},
            {"combo": "oy", "sound": "diptongo 'oi', igual que 'oi' pero al final de palabra", "examples": ["boy", "toy", "enjoy"], "hiato_example": ""},
            {"combo": "oo", "sound": "normalmente 'u' larga, a veces 'u' corta", "examples": ["moon", "food", "book"], "hiato_example": ""},
            {"combo": "ou", "sound": "normalmente diptongo 'au', a veces 'u' larga o 'a' corta", "examples": ["out", "house", "soup"], "hiato_example": ""},
            {"combo": "ow", "sound": "normalmente diptongo 'au', a veces 'ou' larga", "examples": ["cow", "now", "snow"], "hiato_example": ""},
        ],
    },
    {
        "vowel": "U",
        "combos": [
            {"combo": "ue", "sound": "normalmente diptongo 'u' larga", "examples": ["blue", "true", "glue"], "hiato_example": "fuel (fu-el, dos silabas separadas)"},
            {"combo": "ui", "sound": "normalmente diptongo 'u' larga", "examples": ["fruit", "juice", "suit"], "hiato_example": "ruin (ru-in, dos silabas separadas)"},
        ],
    },
]

SOUNDS = [
    {"title": "El sonido TH sin voz (th en 'think')", "explanation": "Se hace poniendo la punta de la lengua entre los dientes y soplando aire, sin usar la voz. No existe en espanol.", "example_words": ["think", "thanks", "three"], "tip": "muerde suavemente la lengua y sopla"},
    {"title": "El sonido TH con voz (th en 'this')", "explanation": "Igual que el anterior (lengua entre los dientes) pero vibrando la garganta (con voz).", "example_words": ["this", "that", "mother"], "tip": "ponele la mano en la garganta, debe vibrar"},
    {"title": "La R del ingles", "explanation": "A diferencia del espanol, la lengua no toca el paladar ni vibra. Queda curvada hacia atras sin tocar nada.", "example_words": ["red", "car", "right"], "tip": "practica decir 'r' sin que la lengua toque el techo de la boca"},
    {"title": "V contra B", "explanation": "En espanol suenan igual, en ingles son sonidos distintos. La V se hace con el labio inferior y los dientes de arriba, la B con los dos labios juntos.", "example_words": ["van", "ban", "very", "berry"], "tip": "compara 'van' (labio-diente) con 'ban' (labios juntos)"},
    {"title": "SH contra CH", "explanation": "SH es un sonido suave y continuo (como mandar a callar 'shhh'). CH es un sonido corto que empieza y corta de golpe.", "example_words": ["she", "shoe", "chair", "cheese"], "tip": ""},
    {"title": "Vocal corta I contra vocal larga EE", "explanation": "Son dos sonidos distintos en ingles aunque en espanol ambos suenan 'i'. La corta es relajada, la larga se estira mas y se sonrien un poco los labios.", "example_words": ["ship", "sheep", "sit", "seat"], "tip": "par minimo clasico: 'ship' (barco) vs 'sheep' (oveja)"},
    {"title": "La E muda al final de palabra", "explanation": "Cuando una palabra termina en 'e' despues de una consonante, esa 'e' casi nunca se pronuncia: solo hace que la vocal anterior suene su nombre (larga).", "example_words": ["make", "like", "home", "cute"], "tip": "compara 'mad' (corta) con 'made' (larga)"},
    {"title": "La terminacion -ED (pasado)", "explanation": "La terminacion -ed de los verbos regulares en pasado tiene 3 sonidos distintos segun la ultima letra del verbo: /t/, /d/ o /id/.", "example_words": ["walked", "played", "wanted"], "tip": "walked suena 't', played suena 'd', wanted suena 'id' (silaba extra)"},
    {"title": "La terminacion -S (plural/tercera persona)", "explanation": "La terminacion -s tambien tiene 3 sonidos distintos: /s/, /z/ o /iz/, segun el sonido anterior.", "example_words": ["cats", "dogs", "watches"], "tip": "cats suena 's', dogs suena 'z', watches suena 'iz' (silaba extra)"},
    {"title": "Acento de palabra (word stress)", "explanation": "En ingles, cambiar que silaba se acentua puede cambiar el significado o la funcion de la palabra (sustantivo vs verbo).", "example_words": ["PRESent", "preSENT", "REcord", "reCORD"], "tip": "escucha la diferencia de enfasis entre las silabas; PRESent es sustantivo (regalo), preSENT es verbo (presentar)"},
    {"title": "Entonacion en preguntas", "explanation": "Las preguntas de si/no suben el tono al final. Las preguntas con palabras Wh- (what, where, why) bajan el tono al final.", "example_words": ["Are you ready", "What is your name"], "tip": "escucha ejemplos y practica subiendo/bajando la voz"},
]
