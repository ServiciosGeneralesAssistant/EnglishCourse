"""Banco de ejercicios de escritura, organizados por nivel CEFR y
etiquetados por tema (tiempo verbal, modal/auxiliar o modismo). No hay
correccion automatica con IA (seria sobre-ingenieria para una app de
practica personal): el usuario escribe su respuesta y despues la compara
el mismo contra una respuesta modelo, como se haria con un cuaderno de
ejercicios de academia.

Tipos de ejercicio:
- "completar": una oracion con un espacio en blanco (gramatica/vocabulario).
  Si trae 2+ opciones en word_bank, se autodetecta cual es la correcta
  (campo derivado "correct_option") y se muestra como seleccion simple
  con correccion inmediata, en vez de texto libre.
- "traducir": una oracion (o modismo) en espanol para traducir al ingles
- "responder": una pregunta abierta en ingles para practicar escritura libre

Nota de alcance: esto NO pretende ser "10 ejercicios por cada tiempo
verbal, modismo y punto de gramatica" (eso serian cientos por nivel);
es una muestra amplia y variada de los temas mas importantes de cada
nivel, pensada para crecer con el uso real.
"""

EXERCISES = [
    # ======================== NIVEL 0 ========================
    {"id": 1, "level": "0", "type": "completar", "topic": "ser/estar (be)", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "My name ___ Maria.", "word_bank": ["am", "is", "are"], "model_answer": "My name is Maria."},
    {"id": 2, "level": "0", "type": "completar", "topic": "tener (have)", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "I ___ two brothers.", "word_bank": ["have", "has"], "model_answer": "I have two brothers."},
    {"id": 3, "level": "0", "type": "completar", "topic": "ser/estar (be)", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "They ___ my friends.", "word_bank": ["am", "is", "are"], "model_answer": "They are my friends."},
    {"id": 4, "level": "0", "type": "completar", "topic": "ser/estar (be)", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "He ___ a doctor.", "word_bank": ["am", "is", "are"], "model_answer": "He is a doctor."},
    {"id": 5, "level": "0", "type": "completar", "topic": "modal: can", "instruction": "Completa la oracion con el modal correcto.", "prompt": "I ___ speak a little English.", "word_bank": ["can", "am"], "model_answer": "I can speak a little English."},
    {"id": 6, "level": "0", "type": "traducir", "topic": "ser/estar (be)", "instruction": "Traduce esta oracion al ingles.", "prompt": "Yo tengo veinte anos.", "word_bank": [], "model_answer": "I am twenty years old."},
    {"id": 7, "level": "0", "type": "traducir", "topic": "ser/estar (be)", "instruction": "Traduce esta oracion al ingles.", "prompt": "Hoy es lunes.", "word_bank": [], "model_answer": "Today is Monday."},
    {"id": 8, "level": "0", "type": "traducir", "topic": "ser/estar (be)", "instruction": "Traduce esta oracion al ingles.", "prompt": "Ella es mi hermana.", "word_bank": [], "model_answer": "She is my sister."},
    {"id": 9, "level": "0", "type": "traducir", "topic": "modal: can", "instruction": "Traduce esta oracion al ingles.", "prompt": "Puedo nadar.", "word_bank": [], "model_answer": "I can swim."},
    {"id": 10, "level": "0", "type": "responder", "topic": "presentaciones", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "What is your name?", "word_bank": [], "model_answer": "My name is [tu nombre]."},
    {"id": 11, "level": "0", "type": "responder", "topic": "presentaciones", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "How old are you?", "word_bank": [], "model_answer": "I am [tu edad] years old."},
    {"id": 12, "level": "0", "type": "responder", "topic": "presentaciones", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "Where are you from?", "word_bank": [], "model_answer": "I am from [tu pais]."},
    {"id": 13, "level": "0", "type": "responder", "topic": "presentaciones", "instruction": "Responde la pregunta en ingles, con una oracion simple.", "prompt": "What is your favorite color?", "word_bank": [], "model_answer": "My favorite color is blue."},
    {"id": 14, "level": "0", "type": "traducir", "topic": "necesidades basicas", "instruction": "Traduce esta expresion al ingles.", "prompt": "Tengo hambre.", "word_bank": [], "model_answer": "I am hungry."},

    # ======================== NIVEL A1 ========================
    {"id": 15, "level": "A1", "type": "completar", "topic": "presente simple", "instruction": "Completa la oracion con la palabra correcta.", "prompt": "I ___ a student.", "word_bank": ["am", "is", "are"], "model_answer": "I am a student."},
    {"id": 16, "level": "A1", "type": "completar", "topic": "presente simple", "instruction": "Completa la oracion con la forma correcta del verbo.", "prompt": "She ___ (go) to the market every day.", "word_bank": ["go", "goes"], "model_answer": "She goes to the market every day."},
    {"id": 17, "level": "A1", "type": "completar", "topic": "presente simple - pregunta", "instruction": "Completa la pregunta con el auxiliar correcto.", "prompt": "___ you like pizza?", "word_bank": ["Do", "Does"], "model_answer": "Do you like pizza?"},
    {"id": 18, "level": "A1", "type": "completar", "topic": "presente simple - negativo", "instruction": "Completa con la forma negativa correcta.", "prompt": "I ___ (not/have) a car.", "word_bank": ["don't have"], "model_answer": "I don't have a car."},
    {"id": 19, "level": "A1", "type": "completar", "topic": "modal: should", "instruction": "Completa con el modal correcto.", "prompt": "You ___ wear a helmet when you ride a bike.", "word_bank": ["should", "am"], "model_answer": "You should wear a helmet when you ride a bike."},
    {"id": 20, "level": "A1", "type": "traducir", "topic": "pedidos", "instruction": "Traduce esta oracion al ingles.", "prompt": "Quisiera un cafe, por favor.", "word_bank": [], "model_answer": "I would like a coffee, please."},
    {"id": 21, "level": "A1", "type": "traducir", "topic": "preguntas basicas", "instruction": "Traduce esta oracion al ingles.", "prompt": "Donde esta el bano?", "word_bank": [], "model_answer": "Where is the bathroom?"},
    {"id": 22, "level": "A1", "type": "traducir", "topic": "presente simple", "instruction": "Traduce esta oracion al ingles.", "prompt": "Ella trabaja los lunes.", "word_bank": [], "model_answer": "She works on Mondays."},
    {"id": 23, "level": "A1", "type": "traducir", "topic": "presente simple - negativo", "instruction": "Traduce esta oracion al ingles.", "prompt": "No me gusta el cafe.", "word_bank": [], "model_answer": "I don't like coffee."},
    {"id": 24, "level": "A1", "type": "responder", "topic": "presente simple", "instruction": "Responde con una oracion completa en ingles.", "prompt": "What do you usually eat for breakfast?", "word_bank": [], "model_answer": "I usually eat eggs and toast for breakfast."},
    {"id": 25, "level": "A1", "type": "responder", "topic": "presente simple - pregunta si/no", "instruction": "Responde con una respuesta corta.", "prompt": "Do you like reading books?", "word_bank": [], "model_answer": "Yes, I do. / No, I don't."},
    {"id": 26, "level": "A1", "type": "responder", "topic": "presente simple", "instruction": "Responde con una oracion completa en ingles.", "prompt": "What time do you usually wake up?", "word_bank": [], "model_answer": "I usually wake up at seven."},
    {"id": 27, "level": "A1", "type": "responder", "topic": "descripciones", "instruction": "Escribe dos oraciones describiendo tu casa.", "prompt": "Describe your house.", "word_bank": [], "model_answer": "My house is small but comfortable. It has two bedrooms and a garden."},
    {"id": 28, "level": "A1", "type": "traducir", "topic": "verbos", "instruction": "Traduce esta oracion al ingles.", "prompt": "Puedo pagar con tarjeta?", "word_bank": [], "model_answer": "Can I pay by card?"},

    # ======================== NIVEL A2 ========================
    {"id": 29, "level": "A2", "type": "completar", "topic": "pasado simple", "instruction": "Completa con el pasado del verbo entre parentesis.", "prompt": "Yesterday, I ___ (go) to the cinema.", "word_bank": ["went"], "model_answer": "Yesterday, I went to the cinema."},
    {"id": 30, "level": "A2", "type": "completar", "topic": "presente simple - negativo", "instruction": "Completa con la forma negativa correcta.", "prompt": "She ___ (not/like) spicy food.", "word_bank": ["doesn't like"], "model_answer": "She doesn't like spicy food."},
    {"id": 31, "level": "A2", "type": "completar", "topic": "pasado simple - pregunta", "instruction": "Completa la pregunta con el auxiliar correcto.", "prompt": "___ you watch the movie last night?", "word_bank": ["Did"], "model_answer": "Did you watch the movie last night?"},
    {"id": 32, "level": "A2", "type": "completar", "topic": "presente continuo", "instruction": "Completa con el presente continuo.", "prompt": "She ___ (study) right now.", "word_bank": ["is studying"], "model_answer": "She is studying right now."},
    {"id": 33, "level": "A2", "type": "completar", "topic": "modal: could", "instruction": "Completa con el modal correcto (sugerencia).", "prompt": "You ___ try the new restaurant downtown.", "word_bank": ["could"], "model_answer": "You could try the new restaurant downtown."},
    {"id": 34, "level": "A2", "type": "traducir", "topic": "futuro (going to)", "instruction": "Traduce esta oracion al ingles.", "prompt": "Voy a reservar un vuelo para el proximo mes.", "word_bank": [], "model_answer": "I'm going to book a flight for next month."},
    {"id": 35, "level": "A2", "type": "traducir", "topic": "presente continuo", "instruction": "Traduce esta oracion al ingles.", "prompt": "Que estas haciendo?", "word_bank": [], "model_answer": "What are you doing?"},
    {"id": 36, "level": "A2", "type": "traducir", "topic": "modal: have to", "instruction": "Traduce esta oracion al ingles.", "prompt": "Tengo que terminar este trabajo hoy.", "word_bank": [], "model_answer": "I have to finish this work today."},
    {"id": 37, "level": "A2", "type": "traducir", "topic": "expresiones utiles", "instruction": "Traduce esta expresion al ingles.", "prompt": "Estoy perdido.", "word_bank": [], "model_answer": "I am lost."},
    {"id": 38, "level": "A2", "type": "responder", "topic": "pasado simple", "instruction": "Responde en ingles contando que hiciste.", "prompt": "What did you do last weekend?", "word_bank": [], "model_answer": "Last weekend, I visited my parents and watched a movie."},
    {"id": 39, "level": "A2", "type": "responder", "topic": "pasado continuo", "instruction": "Responde con una oracion completa.", "prompt": "What were you doing yesterday at 8 pm?", "word_bank": [], "model_answer": "I was watching TV at that time."},
    {"id": 40, "level": "A2", "type": "responder", "topic": "descripciones", "instruction": "Describe a tu mejor amigo/a en dos o tres oraciones.", "prompt": "Could you describe your best friend?", "word_bank": [], "model_answer": "My best friend is very funny and kind. She always helps me when I need it."},
    {"id": 41, "level": "A2", "type": "responder", "topic": "rutinas", "instruction": "Escribe tres oraciones sobre tu rutina diaria.", "prompt": "Describe your daily routine.", "word_bank": [], "model_answer": "I wake up at seven. I have breakfast and go to work. In the evening, I relax and watch TV."},
    {"id": 42, "level": "A2", "type": "traducir", "topic": "pagos", "instruction": "Traduce esta oracion al ingles.", "prompt": "Puedo pagar con tarjeta?", "word_bank": [], "model_answer": "Can I pay by card?"},

    # ======================== NIVEL B1 ========================
    {"id": 43, "level": "B1", "type": "completar", "topic": "primer condicional", "instruction": "Completa con el futuro correcto (primer condicional).", "prompt": "If it rains tomorrow, I ___ (stay) home.", "word_bank": ["will stay"], "model_answer": "If it rains tomorrow, I will stay home."},
    {"id": 44, "level": "B1", "type": "completar", "topic": "presente perfecto", "instruction": "Completa con el presente perfecto.", "prompt": "I ___ (live) in this city for five years.", "word_bank": ["have lived"], "model_answer": "I have lived in this city for five years."},
    {"id": 45, "level": "B1", "type": "completar", "topic": "presente perfecto - pregunta", "instruction": "Completa la pregunta con el auxiliar correcto.", "prompt": "___ you ever been to Europe?", "word_bank": ["Have"], "model_answer": "Have you ever been to Europe?"},
    {"id": 46, "level": "B1", "type": "completar", "topic": "pasado continuo - pregunta", "instruction": "Completa la pregunta con la forma correcta.", "prompt": "What ___ you (do) when the phone rang?", "word_bank": ["were you doing"], "model_answer": "What were you doing when the phone rang?"},
    {"id": 47, "level": "B1", "type": "completar", "topic": "modal: must (deduccion)", "instruction": "Completa con el modal correcto.", "prompt": "He ___ be in a meeting right now; he's not answering.", "word_bank": ["must"], "model_answer": "He must be in a meeting right now; he's not answering."},
    {"id": 48, "level": "B1", "type": "traducir", "topic": "presente perfecto continuo", "instruction": "Traduce esta oracion al ingles.", "prompt": "He estado tratando de manejar mejor mi estres.", "word_bank": [], "model_answer": "I've been trying to manage my stress better."},
    {"id": 49, "level": "B1", "type": "traducir", "topic": "modal: might", "instruction": "Traduce esta oracion al ingles.", "prompt": "Quizas llegue tarde.", "word_bank": [], "model_answer": "I might be late."},
    {"id": 50, "level": "B1", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Esta lloviendo a cantaros.", "word_bank": [], "model_answer": "It's raining cats and dogs."},
    {"id": 51, "level": "B1", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Cuesta un ojo de la cara.", "word_bank": [], "model_answer": "It costs an arm and a leg."},
    {"id": 52, "level": "B1", "type": "responder", "topic": "futuro - planes", "instruction": "Responde en ingles con una oracion completa.", "prompt": "What are your plans for the future?", "word_bank": [], "model_answer": "I plan to improve my English and maybe study abroad someday."},
    {"id": 53, "level": "B1", "type": "responder", "topic": "presente perfecto continuo", "instruction": "Responde con una oracion completa.", "prompt": "How long have you been learning English?", "word_bank": [], "model_answer": "I have been learning English for about a year."},
    {"id": 54, "level": "B1", "type": "responder", "topic": "segundo condicional (intro)", "instruction": "Responde en ingles explicando que harias.", "prompt": "What would you do if you had more free time?", "word_bank": [], "model_answer": "If I had more free time, I would travel more and read more books."},
    {"id": 55, "level": "B1", "type": "responder", "topic": "metas", "instruction": "Responde explicando tu razon en 2-3 oraciones.", "prompt": "What's a goal you want to achieve this year? Explain why.", "word_bank": [], "model_answer": "I want to learn to speak English fluently this year. I need it for my job, and I also want to travel and talk to new people."},
    {"id": 56, "level": "B1", "type": "responder", "topic": "resolver problemas", "instruction": "Describe una situacion real en varias oraciones.", "prompt": "Describe a problem you solved recently at work or school.", "word_bank": [], "model_answer": "Last month, a project at work was behind schedule. I organized a meeting with the team, and we divided the tasks better. We finished on time."},

    # ======================== NIVEL B2 ========================
    {"id": 57, "level": "B2", "type": "completar", "topic": "futuro perfecto", "instruction": "Completa con el futuro perfecto.", "prompt": "By the time she arrives, we ___ (finish) dinner.", "word_bank": ["will have finished"], "model_answer": "By the time she arrives, we will have finished dinner."},
    {"id": 58, "level": "B2", "type": "completar", "topic": "segundo condicional", "instruction": "Completa con el segundo condicional.", "prompt": "If I ___ (know) about the meeting, I would have come.", "word_bank": ["had known"], "model_answer": "If I had known about the meeting, I would have come."},
    {"id": 59, "level": "B2", "type": "completar", "topic": "voz pasiva", "instruction": "Completa con la voz pasiva correcta.", "prompt": "The report ___ (finish) by tomorrow.", "word_bank": ["will be finished"], "model_answer": "The report will be finished by tomorrow."},
    {"id": 60, "level": "B2", "type": "completar", "topic": "estilo indirecto", "instruction": "Completa con el verbo correcto en estilo indirecto.", "prompt": "She said she ___ (be) tired.", "word_bank": ["was"], "model_answer": "She said she was tired."},
    {"id": 61, "level": "B2", "type": "traducir", "topic": "tecnologia", "instruction": "Traduce esta oracion al ingles.", "prompt": "La automatizacion esta cambiando el mercado laboral rapidamente.", "word_bank": [], "model_answer": "Automation is changing the job market rapidly."},
    {"id": 62, "level": "B2", "type": "traducir", "topic": "voz pasiva", "instruction": "Traduce esta oracion al ingles usando voz pasiva.", "prompt": "El informe fue escrito por el equipo de marketing.", "word_bank": [], "model_answer": "The report was written by the marketing team."},
    {"id": 63, "level": "B2", "type": "traducir", "topic": "tercer condicional", "instruction": "Traduce esta oracion al ingles.", "prompt": "Si hubiera estudiado mas, habria aprobado el examen.", "word_bank": [], "model_answer": "If I had studied more, I would have passed the exam."},
    {"id": 64, "level": "B2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "No juzgues un libro por su portada.", "word_bank": [], "model_answer": "Don't judge a book by its cover."},
    {"id": 65, "level": "B2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Dejemos que el pasado sea pasado.", "word_bank": [], "model_answer": "Let bygones be bygones."},
    {"id": 66, "level": "B2", "type": "responder", "topic": "opinion - tecnologia", "instruction": "Da tu opinion con argumentos, en un parrafo corto.", "prompt": "Do you think technology makes people more or less productive? Why?", "word_bank": [], "model_answer": "I think technology makes people more productive, because it automates repetitive tasks. However, it can also be distracting if we don't manage it well."},
    {"id": 67, "level": "B2", "type": "responder", "topic": "opinion - trabajo remoto", "instruction": "Escribe un parrafo corto dando tu opinion.", "prompt": "Write a short paragraph giving your opinion about working from home.", "word_bank": [], "model_answer": "Working from home has both advantages and disadvantages. It saves commuting time and offers more flexibility, but it can also feel isolating and make it harder to separate work from personal life."},
    {"id": 68, "level": "B2", "type": "responder", "topic": "consejos", "instruction": "Responde con un parrafo corto.", "prompt": "What's the best advice you've ever received?", "word_bank": [], "model_answer": "The best advice I ever received was to focus on consistency instead of perfection, because small daily habits add up over time."},
    {"id": 69, "level": "B2", "type": "responder", "topic": "reflexion personal", "instruction": "Describe un error del que aprendiste.", "prompt": "Describe a mistake you learned from.", "word_bank": [], "model_answer": "I once missed an important deadline because I didn't plan ahead. Since then, I always make a weekly schedule to avoid that mistake."},
    {"id": 70, "level": "B2", "type": "traducir", "topic": "respaldo de datos", "instruction": "Traduce esta oracion al ingles.", "prompt": "Deberiamos respaldar nuestros datos regularmente.", "word_bank": [], "model_answer": "We should back up our data regularly."},

    # ======================== NIVEL C1 ========================
    {"id": 71, "level": "C1", "type": "completar", "topic": "inversion", "instruction": "Completa usando inversion (not only...).", "prompt": "Not only ___ (he/arrive) late, but he also forgot the documents.", "word_bank": ["did he arrive"], "model_answer": "Not only did he arrive late, but he also forgot the documents."},
    {"id": 72, "level": "C1", "type": "completar", "topic": "wish + pasado perfecto", "instruction": "Completa expresando un deseo sobre el pasado.", "prompt": "She wishes she ___ (study) harder in college.", "word_bank": ["had studied"], "model_answer": "She wishes she had studied harder in college."},
    {"id": 73, "level": "C1", "type": "completar", "topic": "inversion", "instruction": "Completa usando inversion (never...).", "prompt": "Never ___ (I/see) such a beautiful place.", "word_bank": ["have I seen"], "model_answer": "Never have I seen such a beautiful place."},
    {"id": 74, "level": "C1", "type": "completar", "topic": "condicional mixto", "instruction": "Completa con el condicional mixto correcto.", "prompt": "If she had taken the job, she ___ (be) happier now.", "word_bank": ["would be"], "model_answer": "If she had taken the job, she would be happier now."},
    {"id": 75, "level": "C1", "type": "traducir", "topic": "cortesia formal", "instruction": "Traduce esta oracion al ingles.", "prompt": "Preferiria que abordaramos esto de otra manera.", "word_bank": [], "model_answer": "I'd rather we approached this differently."},
    {"id": 76, "level": "C1", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Eso es mas facil decirlo que hacerlo.", "word_bank": [], "model_answer": "That's easier said than done."},
    {"id": 77, "level": "C1", "type": "traducir", "topic": "wish", "instruction": "Traduce esta oracion al ingles.", "prompt": "Ojala hubiera sabido eso antes.", "word_bank": [], "model_answer": "I wish I had known that before."},
    {"id": 78, "level": "C1", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Es pan comido.", "word_bank": [], "model_answer": "It's a piece of cake."},
    {"id": 79, "level": "C1", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Vamos al grano.", "word_bank": [], "model_answer": "Let's get to the point."},
    {"id": 80, "level": "C1", "type": "responder", "topic": "argumentar", "instruction": "Escribe un parrafo argumentando tu posicion (a favor o en contra).", "prompt": "Argue for or against remote work replacing traditional offices permanently.", "word_bank": [], "model_answer": "While remote work offers flexibility, I don't think it should fully replace offices. In-person collaboration still builds stronger relationships and makes communication more effective for complex projects."},
    {"id": 81, "level": "C1", "type": "responder", "topic": "escritura formal", "instruction": "Escribe un correo formal breve.", "prompt": "Write a short formal email requesting a deadline extension.", "word_bank": [], "model_answer": "Dear Mr. Smith, I am writing to request a short extension on the project deadline due to unexpected delays. Would it be possible to submit the final version by Friday instead? Thank you for your understanding. Best regards, [Your name]"},
    {"id": 82, "level": "C1", "type": "responder", "topic": "cultura", "instruction": "Responde con un parrafo corto.", "prompt": "What's a cultural difference that surprised you when learning English?", "word_bank": [], "model_answer": "I was surprised by how much small talk about the weather is used to start conversations, since in my culture we usually get straight to the point."},
    {"id": 83, "level": "C1", "type": "responder", "topic": "comparar ideas", "instruction": "Escribe un parrafo comparando dos ideas.", "prompt": "Write a short paragraph comparing two ways of learning a language.", "word_bank": [], "model_answer": "Studying grammar rules gives you a strong foundation, while immersion through movies and conversation helps you sound more natural. Ideally, a good learner combines both approaches."},
    {"id": 84, "level": "C1", "type": "traducir", "topic": "modismos", "instruction": "Traduce esta expresion al ingles.", "prompt": "Eso me cuesta un monton de trabajo.", "word_bank": [], "model_answer": "That takes a lot of effort."},

    # ======================== NIVEL C2 ========================
    {"id": 85, "level": "C2", "type": "completar", "topic": "tercer condicional", "instruction": "Completa con el tercer condicional.", "prompt": "Had I known the consequences, I ___ (never/agree) to the plan.", "word_bank": ["would never have agreed"], "model_answer": "Had I known the consequences, I would never have agreed to the plan."},
    {"id": 86, "level": "C2", "type": "completar", "topic": "inversion", "instruction": "Completa usando inversion (little...).", "prompt": "Little ___ (she/know) that the decision would change her life.", "word_bank": ["did she know"], "model_answer": "Little did she know that the decision would change her life."},
    {"id": 87, "level": "C2", "type": "completar", "topic": "inversion", "instruction": "Completa usando inversion (not until...).", "prompt": "Not until I got home ___ (I/realize) I had lost my wallet.", "word_bank": ["did I realize"], "model_answer": "Not until I got home did I realize I had lost my wallet."},
    {"id": 88, "level": "C2", "type": "completar", "topic": "subjuntivo", "instruction": "Completa con el subjuntivo correcto.", "prompt": "It is essential that she ___ (be) present at the meeting.", "word_bank": ["be"], "model_answer": "It is essential that she be present at the meeting."},
    {"id": 89, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Eso esta por verse.", "word_bank": [], "model_answer": "That remains to be seen."},
    {"id": 90, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "No reinventemos la rueda.", "word_bank": [], "model_answer": "Let's not reinvent the wheel."},
    {"id": 91, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Mas vale prevenir que lamentar.", "word_bank": [], "model_answer": "Better safe than sorry."},
    {"id": 92, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Eso es el colmo.", "word_bank": [], "model_answer": "That's the last straw."},
    {"id": 93, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "Hay que tomarlo con pinzas.", "word_bank": [], "model_answer": "Take it with a grain of salt."},
    {"id": 94, "level": "C2", "type": "traducir", "topic": "modismos", "instruction": "Traduce este modismo al ingles.", "prompt": "A cada cerdo le llega su San Martin.", "word_bank": [], "model_answer": "What goes around comes around."},
    {"id": 95, "level": "C2", "type": "responder", "topic": "argumentacion persuasiva", "instruction": "Escribe un parrafo persuasivo sobre un tema de tu eleccion.", "prompt": "Write a persuasive paragraph on a controversial topic of your choice.", "word_bank": [], "model_answer": "Social media platforms should be held more accountable for the content they promote, since algorithms designed purely for engagement often amplify misinformation and harmful content, regardless of its accuracy."},
    {"id": 96, "level": "C2", "type": "responder", "topic": "resumir", "instruction": "Resume con tus propias palabras.", "prompt": "Summarize, in your own words, the main idea of a book or article you've read recently.", "word_bank": [], "model_answer": "The article I read explained how small daily habits compound over time to produce significant results, arguing that consistency matters more than intensity when it comes to personal growth."},
    {"id": 97, "level": "C2", "type": "responder", "topic": "opinion matizada", "instruction": "Escribe un parrafo mostrando ambos lados de un tema.", "prompt": "Write a nuanced opinion on a topic where you can see both sides.", "word_bank": [], "model_answer": "While artificial intelligence raises real concerns about job displacement, it also has the potential to eliminate repetitive tasks and free people up for more creative work, provided the transition is managed responsibly."},
    {"id": 98, "level": "C2", "type": "responder", "topic": "reflexion", "instruction": "Reflexiona sobre tu propio aprendizaje.", "prompt": "Reflect on how learning English has changed the way you think.", "word_bank": [], "model_answer": "Learning English has pushed me to think in different structures and consider ideas from other cultures, which has made me more flexible in how I express and even conceive my thoughts."},

    # ================ SELECCION SIMPLE (opcion multiple) ================
    # Mismo tipo "completar", pero con 2+ opciones en word_bank: se
    # muestran como radio buttons y se autocorrigen al toque (ver
    # _find_correct_option mas abajo).
    {"id": 99, "level": "0", "type": "completar", "topic": "pronombres", "instruction": "Elegi la opcion correcta.", "prompt": "___ is my brother.", "word_bank": ["He", "Him", "His"], "model_answer": "He is my brother."},
    {"id": 100, "level": "0", "type": "completar", "topic": "plural", "instruction": "Elegi la opcion correcta.", "prompt": "I have two ___.", "word_bank": ["cat", "cats", "catses"], "model_answer": "I have two cats."},
    {"id": 101, "level": "0", "type": "completar", "topic": "articulos", "instruction": "Elegi la opcion correcta.", "prompt": "She has ___ apple.", "word_bank": ["a", "an", "the"], "model_answer": "She has an apple."},
    {"id": 102, "level": "A1", "type": "completar", "topic": "presente simple - tercera persona", "instruction": "Elegi la opcion correcta.", "prompt": "He ___ (play) soccer on weekends.", "word_bank": ["play", "plays", "playing"], "model_answer": "He plays soccer on weekends."},
    {"id": 103, "level": "A1", "type": "completar", "topic": "preposiciones de lugar", "instruction": "Elegi la opcion correcta.", "prompt": "The keys are ___ the table.", "word_bank": ["on", "in", "at"], "model_answer": "The keys are on the table."},
    {"id": 104, "level": "A1", "type": "completar", "topic": "pasado simple - be", "instruction": "Elegi la opcion correcta.", "prompt": "They ___ at the party last night.", "word_bank": ["was", "were", "are"], "model_answer": "They were at the party last night."},
    {"id": 105, "level": "A2", "type": "completar", "topic": "comparativos", "instruction": "Elegi la opcion correcta.", "prompt": "This book is ___ than that one.", "word_bank": ["interesting", "more interesting", "most interesting"], "model_answer": "This book is more interesting than that one."},
    {"id": 106, "level": "A2", "type": "completar", "topic": "pasado continuo", "instruction": "Elegi la opcion correcta.", "prompt": "I ___ (watch) TV when you called.", "word_bank": ["watched", "was watching", "watch"], "model_answer": "I was watching TV when you called."},
    {"id": 107, "level": "A2", "type": "completar", "topic": "futuro con going to", "instruction": "Elegi la opcion correcta.", "prompt": "We ___ (go) to the beach tomorrow.", "word_bank": ["go", "going to go", "are going to go"], "model_answer": "We are going to go to the beach tomorrow."},
    {"id": 108, "level": "B1", "type": "completar", "topic": "presente perfecto", "instruction": "Elegi la opcion correcta.", "prompt": "I ___ (never/be) to Japan.", "word_bank": ["never been", "have never been", "has never been"], "model_answer": "I have never been to Japan."},
    {"id": 109, "level": "B1", "type": "completar", "topic": "voz pasiva", "instruction": "Elegi la opcion correcta.", "prompt": "The letter ___ (send) yesterday.", "word_bank": ["sent", "was sent", "is sent"], "model_answer": "The letter was sent yesterday."},
    {"id": 110, "level": "B1", "type": "completar", "topic": "primer condicional", "instruction": "Elegi la opcion correcta.", "prompt": "If it rains, I ___ (stay) home.", "word_bank": ["stay", "will stay", "stayed"], "model_answer": "If it rains, I will stay home."},
    {"id": 111, "level": "B2", "type": "completar", "topic": "segundo condicional", "instruction": "Elegi la opcion correcta.", "prompt": "If I ___ (have) more time, I would travel more.", "word_bank": ["have", "had", "will have"], "model_answer": "If I had more time, I would travel more."},
    {"id": 112, "level": "B2", "type": "completar", "topic": "discurso indirecto", "instruction": "Elegi la opcion correcta.", "prompt": "She said she ___ (be) tired.", "word_bank": ["is", "was", "be"], "model_answer": "She said she was tired."},
    {"id": 113, "level": "B2", "type": "completar", "topic": "voz pasiva - presente perfecto", "instruction": "Elegi la opcion correcta.", "prompt": "The project ___ (complete) already.", "word_bank": ["has been completed", "is completed", "completed"], "model_answer": "The project has been completed already."},
    {"id": 114, "level": "C1", "type": "completar", "topic": "tercer condicional", "instruction": "Elegi la opcion correcta.", "prompt": "If she had studied, she ___ (pass) the exam.", "word_bank": ["would pass", "would have passed", "passed"], "model_answer": "If she had studied, she would have passed the exam."},
    {"id": 115, "level": "C1", "type": "completar", "topic": "inversion", "instruction": "Elegi la opcion correcta.", "prompt": "___ such dedication.", "word_bank": ["I rarely see", "Rarely do I see", "Rarely I see"], "model_answer": "Rarely do I see such dedication."},
    {"id": 116, "level": "C1", "type": "completar", "topic": "subjuntivo", "instruction": "Elegi la opcion correcta.", "prompt": "It is essential that he ___ on time.", "word_bank": ["being", "was", "be"], "model_answer": "It is essential that he be on time."},
    {"id": 117, "level": "C2", "type": "completar", "topic": "condicional mixto", "instruction": "Elegi la opcion correcta.", "prompt": "If I ___ (take) that job, I would be living in London now.", "word_bank": ["took", "had taken", "have taken"], "model_answer": "If I had taken that job, I would be living in London now."},
    {"id": 118, "level": "C2", "type": "completar", "topic": "estructuras enfaticas", "instruction": "Elegi la opcion correcta.", "prompt": "___ was John who solved the problem.", "word_bank": ["It", "This", "There"], "model_answer": "It was John who solved the problem."},
    {"id": 119, "level": "C2", "type": "completar", "topic": "subjuntivo formal", "instruction": "Elegi la opcion correcta.", "prompt": "The committee insists that the report ___ (submit) by Friday.", "word_bank": ["is submitted", "be submitted", "was submitted"], "model_answer": "The committee insists that the report be submitted by Friday."},
]


# --- Seleccion simple con autocorreccion --------------------------------
# Los ejercicios "completar" con word_bank ya tienen las opciones listas
# para mostrarse como seleccion simple (radio buttons) en vez de texto
# libre. En vez de duplicar informacion agregando un campo "respuesta
# correcta" a mano (riesgo de que quede desincronizado de model_answer),
# la derivamos automaticamente: la opcion del word_bank que aparece como
# palabra/frase completa dentro de model_answer es la correcta.
import re


def _find_correct_option(word_bank, model_answer):
    # ordenamos de la opcion mas larga a la mas corta: evita que una
    # opcion corta (ej. "is") "gane" por error cuando en realidad la
    # correcta es una frase mas larga que la contiene (ej. "was sent").
    for option in sorted(word_bank, key=len, reverse=True):
        pattern = r"\b" + re.escape(option) + r"\b"
        if re.search(pattern, model_answer, re.IGNORECASE):
            return option
    return None


for _ex in EXERCISES:
    if _ex["type"] == "completar" and len(_ex["word_bank"]) >= 2:
        _ex["correct_option"] = _find_correct_option(_ex["word_bank"], _ex["model_answer"])
    else:
        _ex["correct_option"] = None
