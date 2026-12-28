"""Banco de gramatica activa: verbos modales/auxiliares (can, could, must,
should, would...) y tiempos verbales con su patron completo de afirmacion,
negacion, pregunta de si/no (+ respuesta corta) y pregunta Wh- (+ respuesta).

Esto es contenido de referencia (no usa el motor SRS): se puede repasar
libremente, como una gramatica de consulta.
"""

MODALS = [
    {
        "modal": "can",
        "meaning": "poder / saber (capacidad), permiso informal, posibilidad general",
        "uses": [
            {"use_es": "Habilidad o capacidad", "example_en": "I can swim.", "example_es": "Puedo nadar."},
            {"use_es": "Permiso informal", "example_en": "Can I use your phone?", "example_es": "Puedo usar tu telefono?"},
            {"use_es": "Posibilidad general", "example_en": "Accidents can happen.", "example_es": "Los accidentes pueden pasar."},
            {"use_es": "Pedido informal", "example_en": "Can you help me?", "example_es": "Me puedes ayudar?"},
        ],
    },
    {
        "modal": "could",
        "meaning": "pasado de can, pedidos/posibilidad mas formales o inciertos",
        "uses": [
            {"use_es": "Habilidad en el pasado", "example_en": "I could run fast when I was young.", "example_es": "Podia correr rapido cuando era joven."},
            {"use_es": "Pedido formal", "example_en": "Could I ask you something?", "example_es": "Podria preguntarte algo?"},
            {"use_es": "Posibilidad (menos segura que can)", "example_en": "It could rain later.", "example_es": "Podria llover mas tarde."},
            {"use_es": "Sugerencia", "example_en": "You could try calling her.", "example_es": "Podrias intentar llamarla."},
        ],
    },
    {
        "modal": "may",
        "meaning": "permiso formal, posibilidad formal",
        "uses": [
            {"use_es": "Permiso formal", "example_en": "May I come in?", "example_es": "Puedo pasar?"},
            {"use_es": "Posibilidad formal", "example_en": "It may rain tomorrow.", "example_es": "Puede que llueva manana."},
        ],
    },
    {
        "modal": "might",
        "meaning": "posibilidad mas incierta que may, sugerencia tentativa",
        "uses": [
            {"use_es": "Posibilidad incierta", "example_en": "She might be late.", "example_es": "Puede que ella llegue tarde."},
            {"use_es": "Sugerencia tentativa", "example_en": "You might want to check that again.", "example_es": "Tal vez quieras revisar eso de nuevo."},
        ],
    },
    {
        "modal": "must",
        "meaning": "obligacion fuerte (regla o conviccion propia), deduccion logica",
        "uses": [
            {"use_es": "Obligacion fuerte", "example_en": "You must wear a seatbelt.", "example_es": "Debes usar el cinturon de seguridad."},
            {"use_es": "Deduccion logica (casi seguro)", "example_en": "He must be tired after the trip.", "example_es": "Debe estar cansado despues del viaje."},
        ],
    },
    {
        "modal": "have to",
        "meaning": "obligacion impuesta por circunstancias externas (no por el hablante)",
        "uses": [
            {"use_es": "Obligacion externa", "example_en": "I have to work tomorrow.", "example_es": "Tengo que trabajar manana."},
            {"use_es": "Negativo = no es necesario (no prohibicion!)", "example_en": "You don't have to come if you're busy.", "example_es": "No tienes que venir si estas ocupado."},
        ],
    },
    {
        "modal": "should",
        "meaning": "consejo o recomendacion, expectativa",
        "uses": [
            {"use_es": "Consejo/recomendacion", "example_en": "You should see a doctor.", "example_es": "Deberias ver a un medico."},
            {"use_es": "Expectativa", "example_en": "The package should arrive tomorrow.", "example_es": "El paquete deberia llegar manana."},
        ],
    },
    {
        "modal": "ought to",
        "meaning": "consejo, similar a should pero menos comun",
        "uses": [
            {"use_es": "Consejo", "example_en": "You ought to apologize.", "example_es": "Deberias disculparte."},
        ],
    },
    {
        "modal": "would",
        "meaning": "situaciones hipoteticas, pedidos corteses, ofrecimientos, habitos pasados",
        "uses": [
            {"use_es": "Hipotetico (condicional)", "example_en": "If I had more time, I would travel more.", "example_es": "Si tuviera mas tiempo, viajaria mas."},
            {"use_es": "Pedido cortes", "example_en": "Would you close the door, please?", "example_es": "Podrias cerrar la puerta, por favor?"},
            {"use_es": "Habito en el pasado", "example_en": "When I was a kid, I would play outside all day.", "example_es": "Cuando era nino, jugaba afuera todo el dia."},
            {"use_es": "Ofrecimiento", "example_en": "Would you like some coffee?", "example_es": "Quieres un cafe?"},
        ],
    },
    {
        "modal": "will",
        "meaning": "futuro simple, decision espontanea, promesa, prediccion",
        "uses": [
            {"use_es": "Decision espontanea / futuro", "example_en": "I will call you later.", "example_es": "Te llamare mas tarde."},
            {"use_es": "Promesa", "example_en": "I will always love you.", "example_es": "Siempre te amare."},
            {"use_es": "Prediccion", "example_en": "It will probably rain tomorrow.", "example_es": "Probablemente llovera manana."},
        ],
    },
    {
        "modal": "shall",
        "meaning": "sugerencia formal (con I/we), futuro formal (poco usado, mas britanico)",
        "uses": [
            {"use_es": "Sugerencia formal", "example_en": "Shall we go?", "example_es": "Vamos?"},
            {"use_es": "Futuro formal (raro)", "example_en": "I shall return.", "example_es": "Regresare."},
        ],
    },
    {
        "modal": "need to",
        "meaning": "necesidad",
        "uses": [
            {"use_es": "Necesidad", "example_en": "I need to finish this report today.", "example_es": "Necesito terminar este informe hoy."},
            {"use_es": "Negativo = no hace falta", "example_en": "You don't need to bring anything.", "example_es": "No necesitas traer nada."},
        ],
    },
]

# Cada tiempo verbal con su patron completo: afirmacion, negacion,
# pregunta de si/no + respuesta corta, y pregunta Wh- + respuesta.
TENSES = [
    {
        "name": "Present Simple",
        "name_es": "Presente simple",
        "use_es": "Rutinas, hechos y verdades generales.",
        "affirmative": "She works in a bank.",
        "negative": "She doesn't work in a bank.",
        "yes_no_question": "Does she work in a bank?",
        "short_answer": "Yes, she does. / No, she doesn't.",
        "wh_question": "Where does she work?",
        "wh_answer": "She works at a bank downtown.",
    },
    {
        "name": "Present Continuous",
        "name_es": "Presente continuo",
        "use_es": "Acciones que estan pasando ahora mismo, o planes futuros confirmados.",
        "affirmative": "They are watching a movie.",
        "negative": "They aren't watching a movie.",
        "yes_no_question": "Are they watching a movie?",
        "short_answer": "Yes, they are. / No, they aren't.",
        "wh_question": "What are they watching?",
        "wh_answer": "They are watching a comedy.",
    },
    {
        "name": "Past Simple",
        "name_es": "Pasado simple",
        "use_es": "Acciones terminadas en un momento especifico del pasado.",
        "affirmative": "He visited his parents last weekend.",
        "negative": "He didn't visit his parents last weekend.",
        "yes_no_question": "Did he visit his parents last weekend?",
        "short_answer": "Yes, he did. / No, he didn't.",
        "wh_question": "When did he visit his parents?",
        "wh_answer": "He visited them last weekend.",
    },
    {
        "name": "Past Continuous",
        "name_es": "Pasado continuo",
        "use_es": "Una accion en progreso en el pasado, a menudo interrumpida por otra.",
        "affirmative": "I was cooking when you called.",
        "negative": "I wasn't cooking when you called.",
        "yes_no_question": "Were you cooking when I called?",
        "short_answer": "Yes, I was. / No, I wasn't.",
        "wh_question": "What were you doing when I called?",
        "wh_answer": "I was cooking dinner.",
    },
    {
        "name": "Present Perfect",
        "name_es": "Presente perfecto",
        "use_es": "Experiencias de vida, o acciones pasadas con resultado en el presente.",
        "affirmative": "I have visited Paris twice.",
        "negative": "I haven't visited Paris.",
        "yes_no_question": "Have you visited Paris?",
        "short_answer": "Yes, I have. / No, I haven't.",
        "wh_question": "How many times have you visited Paris?",
        "wh_answer": "I have visited Paris twice.",
    },
    {
        "name": "Present Perfect Continuous",
        "name_es": "Presente perfecto continuo",
        "use_es": "Una accion que empezo en el pasado y continua hasta ahora; enfatiza la duracion.",
        "affirmative": "I have been studying English for two years.",
        "negative": "I haven't been studying English for very long.",
        "yes_no_question": "Have you been studying English for a long time?",
        "short_answer": "Yes, I have. / No, I haven't.",
        "wh_question": "How long have you been studying English?",
        "wh_answer": "I have been studying English for two years.",
    },
    {
        "name": "Past Perfect",
        "name_es": "Pasado perfecto",
        "use_es": "Una accion que ocurrio antes que otra accion en el pasado.",
        "affirmative": "She had already left when I arrived.",
        "negative": "She hadn't left when I arrived.",
        "yes_no_question": "Had she left when you arrived?",
        "short_answer": "Yes, she had. / No, she hadn't.",
        "wh_question": "Why had she left so early?",
        "wh_answer": "She had left early because of traffic.",
    },
    {
        "name": "Future Simple (will)",
        "name_es": "Futuro simple (will)",
        "use_es": "Predicciones, decisiones espontaneas y promesas.",
        "affirmative": "I will call you tomorrow.",
        "negative": "I won't call you tomorrow.",
        "yes_no_question": "Will you call me tomorrow?",
        "short_answer": "Yes, I will. / No, I won't.",
        "wh_question": "When will you call me?",
        "wh_answer": "I will call you in the morning.",
    },
    {
        "name": "Future (going to)",
        "name_es": "Futuro (going to)",
        "use_es": "Planes ya decididos, o predicciones basadas en evidencia actual.",
        "affirmative": "We are going to travel next month.",
        "negative": "We aren't going to travel next month.",
        "yes_no_question": "Are you going to travel next month?",
        "short_answer": "Yes, we are. / No, we aren't.",
        "wh_question": "Where are you going to travel?",
        "wh_answer": "We are going to travel to Mexico.",
    },
    {
        "name": "First Conditional",
        "name_es": "Primer condicional",
        "use_es": "Situaciones reales o probables en el futuro, y su consecuencia.",
        "affirmative": "If it rains, I will stay home.",
        "negative": "If it doesn't rain, I won't stay home.",
        "yes_no_question": "Will you stay home if it rains?",
        "short_answer": "Yes, I will. / No, I won't.",
        "wh_question": "What will you do if it rains?",
        "wh_answer": "If it rains, I will stay home and read.",
    },
    {
        "name": "Second Conditional",
        "name_es": "Segundo condicional",
        "use_es": "Situaciones hipoteticas o imaginarias en el presente/futuro, poco probables.",
        "affirmative": "If I won the lottery, I would travel the world.",
        "negative": "If I didn't have a job, I wouldn't have money.",
        "yes_no_question": "Would you travel if you won the lottery?",
        "short_answer": "Yes, I would. / No, I wouldn't.",
        "wh_question": "What would you do if you won the lottery?",
        "wh_answer": "If I won the lottery, I would travel the world.",
    },
]
