"""Banco de ejercicios de escritura, organizados por nivel CEFR. No hay
correccion automatica con IA (seria sobre-ingenieria para una app de
practica personal): el usuario escribe su respuesta y despues la compara
el mismo contra una respuesta modelo, como se haria con un cuaderno de
ejercicios de academia.

Tipos de ejercicio:
- "completar": una oracion con un espacio en blanco (gramatica/vocabulario)
- "traducir": una oracion en espanol para traducir al ingles
- "responder": una pregunta abierta en ingles para practicar escritura libre
"""

EXERCISES = [
    # ---------------- NIVEL 0 ----------------
    {"id": 1, "level": "0", "type": "completar", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "My name ___ Maria.", "word_bank": ["am", "is", "are"], "model_answer": "My name is Maria."},
    {"id": 2, "level": "0", "type": "completar", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "I ___ two brothers.", "word_bank": ["have", "has"], "model_answer": "I have two brothers."},
    {"id": 3, "level": "0", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Yo tengo veinte anos.", "word_bank": [], "model_answer": "I am twenty years old."},
    {"id": 4, "level": "0", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Hoy es lunes.", "word_bank": [], "model_answer": "Today is Monday."},
    {"id": 5, "level": "0", "type": "responder", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "What is your name?", "word_bank": [], "model_answer": "My name is [tu nombre]."},
    {"id": 6, "level": "0", "type": "responder", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "How old are you?", "word_bank": [], "model_answer": "I am [tu edad] years old."},

    # ---------------- A1 ----------------
    {"id": 7, "level": "A1", "type": "completar", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "I ___ a student.", "word_bank": ["am", "is", "are"], "model_answer": "I am a student."},
    {"id": 8, "level": "A1", "type": "completar", "instruction": "Completa la oracion con la forma correcta del verbo.", "prompt": "She ___ (go) to the market every day.", "word_bank": ["go", "goes"], "model_answer": "She goes to the market every day."},
    {"id": 9, "level": "A1", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Quisiera un cafe, por favor.", "word_bank": [], "model_answer": "I would like a coffee, please."},
    {"id": 10, "level": "A1", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Donde esta el bano?", "word_bank": [], "model_answer": "Where is the bathroom?"},
    {"id": 11, "level": "A1", "type": "responder", "instruction": "Responde con una oracion completa en ingles.", "prompt": "What do you usually eat for breakfast?", "word_bank": [], "model_answer": "I usually eat eggs and toast for breakfast."},
    {"id": 12, "level": "A1", "type": "responder", "instruction": "Escribe dos oraciones describiendo tu casa.", "prompt": "Describe your house.", "word_bank": [], "model_answer": "My house is small but comfortable. It has two bedrooms and a garden."},

    # ---------------- A2 ----------------
    {"id": 13, "level": "A2", "type": "completar", "instruction": "Completa con el pasado del verbo entre parentesis.", "prompt": "Yesterday, I ___ (go) to the cinema.", "word_bank": ["went"], "model_answer": "Yesterday, I went to the cinema."},
    {"id": 14, "level": "A2", "type": "completar", "instruction": "Completa con la forma negativa correcta.", "prompt": "She ___ (not/like) spicy food.", "word_bank": ["doesn't like"], "model_answer": "She doesn't like spicy food."},
    {"id": 15, "level": "A2", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Voy a reservar un vuelo para el proximo mes.", "word_bank": [], "model_answer": "I'm going to book a flight for next month."},
    {"id": 16, "level": "A2", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Puedo pagar con tarjeta?", "word_bank": [], "model_answer": "Can I pay by card?"},
    {"id": 17, "level": "A2", "type": "responder", "instruction": "Responde en ingles contando que hiciste.", "prompt": "What did you do last weekend?", "word_bank": [], "model_answer": "Last weekend, I visited my parents and watched a movie."},
    {"id": 18, "level": "A2", "type": "responder", "instruction": "Escribe tres oraciones sobre tu rutina diaria.", "prompt": "Describe your daily routine.", "word_bank": [], "model_answer": "I wake up at seven. I have breakfast and go to work. In the evening, I relax and watch TV."},

    # ---------------- B1 ----------------
    {"id": 19, "level": "B1", "type": "completar", "instruction": "Completa con el futuro correcto (primer condicional).", "prompt": "If it rains tomorrow, I ___ (stay) home.", "word_bank": ["will stay"], "model_answer": "If it rains tomorrow, I will stay home."},
    {"id": 20, "level": "B1", "type": "completar", "instruction": "Completa con el presente perfecto.", "prompt": "I ___ (live) in this city for five years.", "word_bank": ["have lived"], "model_answer": "I have lived in this city for five years."},
    {"id": 21, "level": "B1", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "He estado tratando de manejar mejor mi estres.", "word_bank": [], "model_answer": "I've been trying to manage my stress better."},
    {"id": 22, "level": "B1", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Cuales son tus planes para el futuro?", "word_bank": [], "model_answer": "What are your plans for the future?"},
    {"id": 23, "level": "B1", "type": "responder", "instruction": "Responde explicando tu razon en 2-3 oraciones.", "prompt": "What's a goal you want to achieve this year? Explain why.", "word_bank": [], "model_answer": "I want to learn to speak English fluently this year. I need it for my job, and I also want to travel and talk to new people."},
    {"id": 24, "level": "B1", "type": "responder", "instruction": "Describe una situacion real en varias oraciones.", "prompt": "Describe a problem you solved recently at work or school.", "word_bank": [], "model_answer": "Last month, a project at work was behind schedule. I organized a meeting with the team, and we divided the tasks better. We finished on time."},

    # ---------------- B2 ----------------
    {"id": 25, "level": "B2", "type": "completar", "instruction": "Completa con el futuro perfecto.", "prompt": "By the time she arrives, we ___ (finish) dinner.", "word_bank": ["will have finished"], "model_answer": "By the time she arrives, we will have finished dinner."},
    {"id": 26, "level": "B2", "type": "completar", "instruction": "Completa con el segundo condicional.", "prompt": "If I ___ (know) about the meeting, I would have come.", "word_bank": ["had known"], "model_answer": "If I had known about the meeting, I would have come."},
    {"id": 27, "level": "B2", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "La automatizacion esta cambiando el mercado laboral rapidamente.", "word_bank": [], "model_answer": "Automation is changing the job market rapidly."},
    {"id": 28, "level": "B2", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Deberiamos respaldar nuestros datos regularmente.", "word_bank": [], "model_answer": "We should back up our data regularly."},
    {"id": 29, "level": "B2", "type": "responder", "instruction": "Da tu opinion con argumentos, en un parrafo corto.", "prompt": "Do you think technology makes people more or less productive? Why?", "word_bank": [], "model_answer": "I think technology makes people more productive, because it automates repetitive tasks. However, it can also be distracting if we don't manage it well."},
    {"id": 30, "level": "B2", "type": "responder", "instruction": "Escribe un parrafo corto dando tu opinion.", "prompt": "Write a short paragraph giving your opinion about working from home.", "word_bank": [], "model_answer": "Working from home has both advantages and disadvantages. It saves commuting time and offers more flexibility, but it can also feel isolating and make it harder to separate work from personal life."},

    # ---------------- C1 ----------------
    {"id": 31, "level": "C1", "type": "completar", "instruction": "Completa usando inversion (not only...).", "prompt": "Not only ___ (he/arrive) late, but he also forgot the documents.", "word_bank": ["did he arrive"], "model_answer": "Not only did he arrive late, but he also forgot the documents."},
    {"id": 32, "level": "C1", "type": "completar", "instruction": "Completa expresando un deseo sobre el pasado (wish + pasado perfecto).", "prompt": "She wishes she ___ (study) harder in college.", "word_bank": ["had studied"], "model_answer": "She wishes she had studied harder in college."},
    {"id": 33, "level": "C1", "type": "traducir", "instruction": "Traduce esta oracion al ingles.", "prompt": "Preferiria que abordaramos esto de otra manera.", "word_bank": [], "model_answer": "I'd rather we approached this differently."},
    {"id": 34, "level": "C1", "type": "traducir", "instruction": "Traduce este modismo al ingles.", "prompt": "Eso es mas facil decirlo que hacerlo.", "word_bank": [], "model_answer": "That's easier said than done."},
    {"id": 35, "level": "C1", "type": "responder", "instruction": "Escribe un parrafo argumentando tu posicion (a favor o en contra).", "prompt": "Argue for or against remote work replacing traditional offices permanently.", "word_bank": [], "model_answer": "While remote work offers flexibility, I don't think it should fully replace offices. In-person collaboration still builds stronger relationships and makes communication more effective for complex projects."},
    {"id": 36, "level": "C1", "type": "responder", "instruction": "Escribe un correo formal breve.", "prompt": "Write a short formal email requesting a deadline extension.", "word_bank": [], "model_answer": "Dear Mr. Smith, I am writing to request a short extension on the project deadline due to unexpected delays. Would it be possible to submit the final version by Friday instead? Thank you for your understanding. Best regards, [Your name]"},

    # ---------------- C2 ----------------
    {"id": 37, "level": "C2", "type": "completar", "instruction": "Completa con el tercer condicional.", "prompt": "Had I known the consequences, I ___ (never/agree) to the plan.", "word_bank": ["would never have agreed"], "model_answer": "Had I known the consequences, I would never have agreed to the plan."},
    {"id": 38, "level": "C2", "type": "completar", "instruction": "Completa usando inversion (little...).", "prompt": "Little ___ (she/know) that the decision would change her life.", "word_bank": ["did she know"], "model_answer": "Little did she know that the decision would change her life."},
    {"id": 39, "level": "C2", "type": "traducir", "instruction": "Traduce este modismo al ingles.", "prompt": "Eso esta por verse.", "word_bank": [], "model_answer": "That remains to be seen."},
    {"id": 40, "level": "C2", "type": "traducir", "instruction": "Traduce este modismo al ingles.", "prompt": "No reinventemos la rueda.", "word_bank": [], "model_answer": "Let's not reinvent the wheel."},
    {"id": 41, "level": "C2", "type": "responder", "instruction": "Escribe un parrafo persuasivo sobre un tema de tu eleccion.", "prompt": "Write a persuasive paragraph on a controversial topic of your choice.", "word_bank": [], "model_answer": "Social media platforms should be held more accountable for the content they promote, since algorithms designed purely for engagement often amplify misinformation and harmful content, regardless of its accuracy."},
    {"id": 42, "level": "C2", "type": "responder", "instruction": "Resume con tus propias palabras.", "prompt": "Summarize, in your own words, the main idea of a book or article you've read recently.", "word_bank": [], "model_answer": "The article I read explained how small daily habits compound over time to produce significant results, arguing that consistency matters more than intensity when it comes to personal growth."},
]
