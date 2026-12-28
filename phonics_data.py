"""Seccion de fonetica: antes de aprender frases, aprender a producir los
sonidos del ingles. No usa el sistema de repeticion espaciada (no son
"frases que dominar"), es una referencia + practica de pronunciacion que
el usuario puede repasar en cualquier momento.

Cada entrada tiene: category ("alfabeto" o "sonidos"), title, explanation
(en espanol, pensado para hispanohablantes), example_words (lista de
palabras en ingles para escuchar/repetir), tip (dato practico opcional).
"""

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
    {"title": "Acento de palabra (word stress)", "explanation": "En ingles, cambiar que silaba se acentua puede cambiar el significado o la funcion de la palabra (sustantivo vs verbo).", "example_words": ["PRESent (sustantivo)", "preSENT (verbo)", "REcord (sustantivo)", "reCORD (verbo)"], "tip": "escucha la diferencia de enfasis entre las silabas"},
    {"title": "Entonacion en preguntas", "explanation": "Las preguntas de si/no suben el tono al final. Las preguntas con palabras Wh- (what, where, why) bajan el tono al final.", "example_words": ["Are you ready? (sube)", "What is your name? (baja)"], "tip": "escucha ejemplos y practica subiendo/bajando la voz"},
]
