"""
Devuelve una lista de diccionarios, donde cada diccionario representa una pregunta.
"""
# Define y devuelve las preguntas de la categoría Geografía.

def preguntas_geografia():
    preguntas_geografia = [
        {"pregunta": "¿Cuál es el río más largo del mundo?",
         "opciones": ["A) Amazonas", "B) Nilo", "C) Misisipi", "D) Yangtsé"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿En qué continente está Chile?",
         "opciones": ["A) África", "B) Asia", "C) Europa", "D) América del Sur"],
         "respuesta_correcta": "D"},
        {"pregunta": "¿Cuál es el país más poblado del mundo?",
         "opciones": ["A) India", "B) Estados Unidos", "C) China", "D) Rusia"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Qué océano baña las costas de Australia al este?",
         "opciones": ["A) Atlántico", "B) Índico", "C) Pacífico", "D) Antártico"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Cuál es la montaña más alta del mundo?",
         "opciones": ["A) K2", "B) Everest", "C) Kilimanjaro", "D) Aconcagua"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál es la capital de Canadá?",
         "opciones": ["A) Toronto", "B) Montreal", "C) Vancouver", "D) Ottawa"],
         "respuesta_correcta": "D"},
        {"pregunta": "¿En qué país se encuentra la ciudad de Dubái?",
         "opciones": ["A) Arabia Saudita", "B) Qatar", "C) Emiratos Árabes Unidos", "D) Omán"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Qué país tiene más islas en el mundo?",
         "opciones": ["A) Indonesia", "B) Canadá", "C) Suecia", "D) Filipinas"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Cuál es el desierto más grande del planeta?",
         "opciones": ["A) Sahara", "B) Gobi", "C) Atacama", "D) Kalahari"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Dónde se encuentra la Torre Eiffel?",
         "opciones": ["A) Londres", "B) París", "C) Roma", "D) Bruselas"],
         "respuesta_correcta": "B"}
    ]
    return preguntas_geografia


# Define y devuelve las preguntas de la categoría Historia.

def preguntas_historia():
    preguntas_historia = [
        {"pregunta": "¿Quién descubrió América?",
         "opciones": ["A) Cristóbal Colón", "B) Marco Polo", "C) Hernán Cortés", "D) Francisco Pizarro"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿En qué año comenzó la Segunda Guerra Mundial?",
         "opciones": ["A) 1914", "B) 1939", "C) 1945", "D) 1929"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿En qué país tuvo lugar la Revolución Francesa?",
         "opciones": ["A) Inglaterra", "B) Alemania", "C) Francia", "D) Italia"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Qué faraón ordenó la construcción de la Gran Pirámide de Guiza?",
         "opciones": ["A) Ramsés II", "B) Keops", "C) Tutankamón", "D) Akhenatón"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Quién fue el primer presidente de Estados Unidos?",
         "opciones": ["A) Abraham Lincoln", "B) Thomas Jefferson", "C) George Washington", "D) John Adams"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿En qué año cayó el Imperio Romano de Occidente?",
         "opciones": ["A) 410", "B) 476", "C) 1453", "D) 800"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Qué tratado puso fin a la Primera Guerra Mundial?",
         "opciones": ["A) Tratado de Versalles", "B) Tratado de Tordesillas", "C) Tratado de Utrecht",
                      "D) Tratado de París"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Quién lideró la independencia de la India?",
         "opciones": ["A) Mahatma Gandhi", "B) Jawaharlal Nehru", "C) Indira Gandhi", "D) Subhas Chandra Bose"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿En qué año empezó la Guerra Civil Española?",
         "opciones": ["A) 1936", "B) 1923", "C) 1941", "D) 1918"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿En qué ciudad se firmó la Declaración de Independencia de Estados Unidos?",
         "opciones": ["A) Nueva York", "B) Boston", "C) Filadelfia", "D) Washington D.C."],
         "respuesta_correcta": "C"}
    ]
    return preguntas_historia


# Define y devuelve las preguntas de la categoría Deporte.

def preguntas_deporte():
    preguntas_deporte = [
        {"pregunta": "¿En qué país se originó el fútbol?",
         "opciones": ["A) Brasil", "B) Alemania", "C) Inglaterra", "D) Italia"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Cuántos jugadores hay en un equipo de baloncesto profesional?",
         "opciones": ["A) 5", "B) 6", "C) 7", "D) 11"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Quién tiene más títulos de Grand Slam en tenis masculino?",
         "opciones": ["A) Roger Federer", "B) Rafael Nadal", "C) Novak Djokovic", "D) Pete Sampras"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿En qué deporte destaca Michael Phelps?",
         "opciones": ["A) Atletismo", "B) Natación", "C) Gimnasia", "D) Fútbol"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál es el país con más Copas del Mundo de fútbol?",
         "opciones": ["A) Argentina", "B) Alemania", "C) Brasil", "D) Francia"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿En qué deporte se usa la raqueta y la pelota amarilla?",
         "opciones": ["A) Tenis", "B) Golf", "C) Béisbol", "D) Hockey"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Dónde se celebraron los Juegos Olímpicos de 2016?",
         "opciones": ["A) Tokio", "B) Río de Janeiro", "C) Londres", "D) Pekín"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál es el equipo de fútbol con más títulos de Champions League?",
         "opciones": ["A) FC Barcelona", "B) Bayern Múnich", "C) Juventus", "D) Real Madrid"],
         "respuesta_correcta": "D"},
        {"pregunta": "¿Quién es conocido como el “Rey del fútbol”?",
         "opciones": ["A) Maradona", "B) Pelé", "C) Messi", "D) Cristiano Ronaldo"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuántos puntos vale un triple en baloncesto?",
         "opciones": ["A) 1", "B) 2", "C) 3", "D) 4"],
         "respuesta_correcta": "C"}
    ]
    return preguntas_deporte


# Define y devuelve las preguntas de la categoría Ciencia.

def preguntas_ciencia():
    preguntas_ciencia = [
        {"pregunta": "¿Cuál es el planeta más grande del sistema solar?",
         "opciones": ["A) Tierra", "B) Saturno", "C) Júpiter", "D) Marte"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Qué científico formuló la teoría de la relatividad?",
         "opciones": ["A) Newton", "B) Einstein", "C) Galileo", "D) Tesla"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál es el elemento químico con el símbolo O?",
         "opciones": ["A) Oro", "B) Oxígeno", "C) Osmio", "D) Oxalato"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cómo se llama el proceso por el que las plantas producen su alimento?",
         "opciones": ["A) Fotosíntesis", "B) Respiración", "C) Germinación", "D) Digestión"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Qué órgano es responsable de bombear sangre en el cuerpo humano?",
         "opciones": ["A) Pulmón", "B) Hígado", "C) Riñón", "D) Corazón"],
         "respuesta_correcta": "D"},
        {"pregunta": "¿Cuál es la unidad básica de la vida?",
         "opciones": ["A) Átomo", "B) Molécula", "C) Célula", "D) Cromosoma"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Cuál es el metal más ligero?",
         "opciones": ["A) Hierro", "B) Litio", "C) Plomo", "D) Cobre"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Qué gas es necesario para la respiración humana?",
         "opciones": ["A) Dióxido de carbono", "B) Oxígeno", "C) Nitrógeno", "D) Argón"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿En qué estado se encuentra el agua a temperatura ambiente?",
         "opciones": ["A) Sólido", "B) Líquido", "C) Gaseoso", "D) Plasma"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Qué fuerza nos mantiene pegados al suelo?",
         "opciones": ["A) Magnética", "B) Gravitacional", "C) Centrípeta", "D) Electroestática"],
         "respuesta_correcta": "B"}
    ]
    return preguntas_ciencia


# Define y devuelve las preguntas de la categoría Entretenimiento.

def preguntas_entretenimiento():
    preguntas_entretenimiento = [
        {"pregunta": "¿Quién es el creador de “Harry Potter”?",
         "opciones": ["A) J.R.R. Tolkien", "B) J.K. Rowling", "C) George R.R. Martin", "D) Stephen King"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál es el nombre de la princesa en “La Bella y la Bestia”?",
         "opciones": ["A) Ariel", "B) Bella", "C) Cenicienta", "D) Aurora"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Qué superhéroe tiene como alter ego a Bruce Wayne?",
         "opciones": ["A) Superman", "B) Spiderman", "C) Iron Man", "D) Batman"],
         "respuesta_correcta": "D"},
        {"pregunta": "¿Quién canta “Shape of You”?",
         "opciones": ["A) Ed Sheeran", "B) Justin Bieber", "C) Adele", "D) Ariana Grande"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿En qué serie aparece el personaje Walter White?",
         "opciones": ["A) Lost", "B) Breaking Bad", "C) The Walking Dead", "D) Mad Men"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿Cuál fue la primera película animada de Disney?",
         "opciones": ["A) Blancanieves y los siete enanitos", "B) Dumbo", "C) Bambi", "D) Cenicienta"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Quién interpreta a Iron Man en el cine?",
         "opciones": ["A) Chris Evans", "B) Chris Hemsworth", "C) Robert Downey Jr.", "D) Tom Holland"],
         "respuesta_correcta": "C"},
        {"pregunta": "¿Qué instrumento toca Sherlock Holmes?",
         "opciones": ["A) Piano", "B) Violín", "C) Guitarra", "D) Saxofón"],
         "respuesta_correcta": "B"},
        {"pregunta": "¿En qué película aparece el “Halcón Milenario”?",
         "opciones": ["A) Star Wars", "B) Star Trek", "C) Avatar", "D) Matrix"],
         "respuesta_correcta": "A"},
        {"pregunta": "¿Quién pintó “La Mona Lisa”?",
         "opciones": ["A) Miguel Ángel", "B) Leonardo da Vinci", "C) Rafael", "D) Botticelli"],
         "respuesta_correcta": "B"}
    ]
    return preguntas_entretenimiento


