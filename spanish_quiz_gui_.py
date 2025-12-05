import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from gtts import gTTS
from playsound import playsound
import tempfile
import os
import random
import streamlit as st

# =========================================================
# 🇲🇽 COLORS
# =========================================================
MEX_GREEN = "#006847"
MEX_RED   = "#CE1126"
MEX_WHITE = "#FFFFFF"

BG_COLOR  = MEX_WHITE
BTN_COLOR = MEX_GREEN
BTN_TEXT  = MEX_WHITE
ACCENT    = MEX_RED


# =========================================================
# 1. TRAINING QUESTIONS (structured)
# =========================================================
TRAIN_QUESTIONS = [
    {
        "text": "Pronombre: yo. Sustantivo: el balón. Acción: pasar. Situación: tu compañero está libre en la banda.",
        "pronoun": "yo",
        "infinitive": "pasar",
        "conjugated": "paso",
        "model": "Yo paso el balón a mi compañero que está libre en la banda.",
        "hint": "I pass the ball to my teammate who is free on the wing."
    },
    {
        "text": "Pronombre: tú. Sustantivo: el portero. Acción: gritar. Situación: estás organizando la defensa en un córner.",
        "pronoun": "tú",
        "infinitive": "gritar",
        "conjugated": "gritas",
        "model": "Tú gritas al portero mientras organizas la defensa en un córner.",
        "hint": "You shout to the goalkeeper while you organise the defence at a corner."
    },
    {
        "text": "Pronombre: usted. Sustantivo: el árbitro. Acción: preguntar. Situación: quieres saber por qué no te dio la falta.",
        "pronoun": "usted",
        "infinitive": "preguntar",
        "conjugated": "pregunta",
        "model": "Usted pregunta al árbitro por qué no le dio la falta.",
        "hint": "You (formal) ask the referee why he didn’t give you the foul."
    },
    {
        "text": "Pronombre: él. Sustantivo: el delantero. Acción: rematar. Situación: recibe un centro perfecto dentro del área.",
        "pronoun": "él",
        "infinitive": "rematar",
        "conjugated": "remata",
        "model": "Él remata un centro perfecto dentro del área.",
        "hint": "He finishes a perfect cross inside the box."
    },
    {
        "text": "Pronombre: ella. Sustantivo: la capitana. Acción: motivar. Situación: habla al equipo antes del partido.",
        "pronoun": "ella",
        "infinitive": "motivar",
        "conjugated": "motiva",
        "model": "Ella motiva al equipo hablando antes del partido.",
        "hint": "She motivates the team by speaking before the match."
    },
    {
        "text": "Pronombre: nosotros. Sustantivo: el entrenador. Acción: escuchar. Situación: da instrucciones tácticas en el descanso.",
        "pronoun": "nosotros",
        "infinitive": "escuchar",
        "conjugated": "escuchamos",
        "model": "Nosotros escuchamos al entrenador que da instrucciones tácticas en el descanso.",
        "hint": "We listen to the coach giving tactical instructions at half-time."
    },
    {
        "text": "Pronombre: vosotros. Sustantivo: los fans. Acción: saludar. Situación: están celebrando la victoria.",
        "pronoun": "vosotros",
        "infinitive": "saludar",
        "conjugated": "saludáis",
        "model": "Vosotros saludáis a los fans que están celebrando la victoria.",
        "hint": "You all wave to the fans who are celebrating the win."
    },
    {
        "text": "Pronombre: ellos. Sustantivo: los defensas. Acción: marcar. Situación: el rival inicia un contraataque.",
        "pronoun": "ellos",
        "infinitive": "marcar",
        "conjugated": "marcan",
        "model": "Ellos marcan al rival cuando inicia un contraataque.",
        "hint": "They mark the opponent when a counter-attack starts."
    },
    {
        "text": "Pronombre: ellas. Sustantivo: las mediocampistas. Acción: controlar. Situación: reciben el balón bajo presión.",
        "pronoun": "ellas",
        "infinitive": "controlar",
        "conjugated": "controlan",
        "model": "Ellas controlan el balón bajo presión en el mediocampo.",
        "hint": "They (female) control the ball under pressure in midfield."
    },
    {
        "text": "Pronombre: yo. Sustantivo: el árbitro asistente. Acción: señalar. Situación: levanta la bandera por fuera de juego.",
        "pronoun": "yo",
        "infinitive": "señalar",
        "conjugated": "señalo",
        "model": "Yo señalo al árbitro asistente que levanta la bandera por fuera de juego.",
        "hint": "I point to the assistant referee who raises the offside flag."
    },
    {
        "text": "Pronombre: tú. Sustantivo: el capitán. Acción: escoger. Situación: te pide decidir quién tira el penalti.",
        "pronoun": "tú",
        "infinitive": "escoger",
        "conjugated": "escoges",
        "model": "Tú escoges al jugador que va a tirar el penalti.",
        "hint": "You choose the player who will take the penalty."
    },
    {
        "text": "Pronombre: usted. Sustantivo: la afición. Acción: agradecer. Situación: te aplauden al final del partido.",
        "pronoun": "usted",
        "infinitive": "agradecer",
        "conjugated": "agradece",
        "model": "Usted agradece a la afición que lo aplaude al final del partido.",
        "hint": "You (formal) thank the fans who applaud you at the end of the match."
    },
    {
        "text": "Pronombre: él. Sustantivo: el defensa central. Acción: cortar. Situación: el rival intenta un pase filtrado.",
        "pronoun": "él",
        "infinitive": "cortar",
        "conjugated": "corta",
        "model": "Él corta un pase filtrado del rival.",
        "hint": "He cuts out a through ball from the opponent."
    },
    {
        "text": "Pronombre: ella. Sustantivo: la delantera. Acción: celebrar. Situación: marca un gol en el último minuto.",
        "pronoun": "ella",
        "infinitive": "celebrar",
        "conjugated": "celebra",
        "model": "Ella celebra porque marca un gol en el último minuto.",
        "hint": "She celebrates because she scores a goal in the last minute."
    },
    {
        "text": "Pronombre: nosotros. Sustantivo: el trofeo. Acción: levantar. Situación: ganamos la final del torneo.",
        "pronoun": "nosotros",
        "infinitive": "levantar",
        "conjugated": "levantamos",
        "model": "Nosotros levantamos el trofeo porque ganamos la final del torneo.",
        "hint": "We lift the trophy because we win the final."
    }
]

train_index = 0
train_correct = 0
train_attempts = 0
answers_file = "respuestas_quiz.txt"
show_train_text = False


# =========================================================
# 2. DRIBBLE QUESTIONS (BASE + NEW WITH HINTS)
# =========================================================
DRIBBLE_BASE = [
    {
        "pronoun": "yo",
        "infinitive": "pasar",
        "conjugated": "paso",
        "situation": "el balón a mi compañero que está libre en la banda.",
        "model": "Yo paso el balón a mi compañero que está libre en la banda."
    },
    {
        "pronoun": "tú",
        "infinitive": "marcar",
        "conjugated": "marcas",
        "situation": "al delantero rival dentro del área.",
        "model": "Tú marcas al delantero rival dentro del área."
    },
    {
        "pronoun": "él",
        "infinitive": "rematar",
        "conjugated": "remata",
        "situation": "un centro perfecto dentro del área.",
        "model": "Él remata un centro perfecto dentro del área."
    },
    {
        "pronoun": "ella",
        "infinitive": "celebrar",
        "conjugated": "celebra",
        "situation": "después de marcar un gol en el último minuto.",
        "model": "Ella celebra después de marcar un gol en el último minuto."
    },
    {
        "pronoun": "nosotros",
        "infinitive": "controlar",
        "conjugated": "controlamos",
        "situation": "el partido desde el mediocampo.",
        "model": "Nosotros controlamos el partido desde el mediocampo."
    },
    {
        "pronoun": "vosotros",
        "infinitive": "combinar",
        "conjugated": "combináis",
        "situation": "rápido para romper la defensa rival.",
        "model": "Vosotros combináis rápido para romper la defensa rival."
    },
    {
        "pronoun": "ellos",
        "infinitive": "presionar",
        "conjugated": "presionan",
        "situation": "al portero cuando controla el balón con los pies.",
        "model": "Ellos presionan al portero cuando controla el balón con los pies."
    },
    {
        "pronoun": "ellas",
        "infinitive": "desmarcarse",
        "conjugated": "se desmarcan",
        "situation": "a la espalda de la defensa.",
        "model": "Ellas se desmarcan a la espalda de la defensa."
    },
    {
        "pronoun": "yo",
        "infinitive": "distribuir",
        "conjugated": "distribuyo",
        "situation": "el balón desde el mediocentro.",
        "model": "Yo distribuyo el balón desde el mediocentro."
    },
    {
        "pronoun": "tú",
        "infinitive": "desbordar",
        "conjugated": "desbordas",
        "situation": "por la banda derecha.",
        "model": "Tú desbordas por la banda derecha."
    },
    {
        "pronoun": "él",
        "infinitive": "organizar",
        "conjugated": "organiza",
        "situation": "la defensa en un córner.",
        "model": "Él organiza la defensa en un córner."
    },
    {
        "pronoun": "ella",
        "infinitive": "animar",
        "conjugated": "anima",
        "situation": "al equipo cuando van perdiendo.",
        "model": "Ella anima al equipo cuando van perdiendo."
    },
    {
        "pronoun": "nosotros",
        "infinitive": "replegar",
        "conjugated": "replegamos",
        "situation": "rápido cuando el rival sale al contraataque.",
        "model": "Nosotros replegamos rápido cuando el rival sale al contraataque."
    },
    {
        "pronoun": "vosotros",
        "infinitive": "saludar",
        "conjugated": "saludáis",
        "situation": "a la afición después del partido.",
        "model": "Vosotros saludáis a la afición después del partido."
    },
    {
        "pronoun": "ellos",
        "infinitive": "cortar",
        "conjugated": "cortan",
        "situation": "los pases filtrados del rival.",
        "model": "Ellos cortan los pases filtrados del rival."
    }
]

NEW_DRIBBLE_QUESTIONS = [
    {
        "pronoun": "yo",
        "infinitive": "intentar",
        "conjugated": "intento",
        "situation": "un pase en profundidad entre los defensas.",
        "model": "Yo intento un pase en profundidad entre los defensas.",
        "hint": "I try a through ball between the defenders."
    },
    {
        "pronoun": "tú",
        "infinitive": "bloquear",
        "conjugated": "bloqueas",
        "situation": "el disparo del rival dentro del área.",
        "model": "Tú bloqueas el disparo del rival dentro del área.",
        "hint": "You block the opponent’s shot inside the box."
    },
    {
        "pronoun": "él",
        "infinitive": "recibir",
        "conjugated": "recibe",
        "situation": "el balón de espaldas a la portería.",
        "model": "Él recibe el balón de espaldas a la portería.",
        "hint": "He receives the ball with his back to goal."
    },
    {
        "pronoun": "ella",
        "infinitive": "asistir",
        "conjugated": "asiste",
        "situation": "a su compañera con un pase perfecto.",
        "model": "Ella asiste a su compañera con un pase perfecto.",
        "hint": "She assists her teammate with a perfect pass."
    },
    {
        "pronoun": "nosotros",
        "infinitive": "tapar",
        "conjugated": "tapamos",
        "situation": "las líneas de pase del mediocampo rival.",
        "model": "Nosotros tapamos las líneas de pase del mediocampo rival.",
        "hint": "We cover the opponent’s passing lanes in midfield."
    },
    {
        "pronoun": "vosotros",
        "infinitive": "proteger",
        "conjugated": "protegéis",
        "situation": "el balón cerca de la banda.",
        "model": "Vosotros protegéis el balón cerca de la banda.",
        "hint": "You all protect the ball near the touchline."
    },
    {
        "pronoun": "ellos",
        "infinitive": "romper",
        "conjugated": "rompen",
        "situation": "la presión alta con un pase largo.",
        "model": "Ellos rompen la presión alta con un pase largo.",
        "hint": "They break the high press with a long pass."
    },
    {
        "pronoun": "ellas",
        "infinitive": "anticipar",
        "conjugated": "se anticipan",
        "situation": "al pase del mediocampista rival.",
        "model": "Ellas se anticipan al pase del mediocampista rival.",
        "hint": "They (females) anticipate the rival midfielder’s pass."
    },
    {
        "pronoun": "yo",
        "infinitive": "controlar",
        "conjugated": "controlo",
        "situation": "el balón bajo presión.",
        "model": "Yo controlo el balón bajo presión.",
        "hint": "I control the ball under pressure."
    },
    {
        "pronoun": "tú",
        "infinitive": "finalizar",
        "conjugated": "finalizas",
        "situation": "la jugada con un disparo colocado.",
        "model": "Tú finalizas la jugada con un disparo colocado.",
        "hint": "You finish the play with a placed shot."
    },
    {
        "pronoun": "él",
        "infinitive": "prolongar",
        "conjugated": "prolonga",
        "situation": "el balón con un toque de cabeza.",
        "model": "Él prolonga el balón con un toque de cabeza.",
        "hint": "He flicks on the ball with a header."
    },
    {
        "pronoun": "ella",
        "infinitive": "interceptar",
        "conjugated": "intercepta",
        "situation": "el pase que iba hacia el delantero.",
        "model": "Ella intercepta el pase que iba hacia el delantero.",
        "hint": "She intercepts the pass that was going to the striker."
    },
    {
        "pronoun": "nosotros",
        "infinitive": "abrir",
        "conjugated": "abrimos",
        "situation": "el campo tocando rápido por las bandas.",
        "model": "Nosotros abrimos el campo tocando rápido por las bandas.",
        "hint": "We stretch the pitch by playing quickly out wide."
    },
    {
        "pronoun": "vosotros",
        "infinitive": "apoyar",
        "conjugated": "apoyáis",
        "situation": "al jugador que lleva el balón.",
        "model": "Vosotros apoyáis al jugador que lleva el balón.",
        "hint": "You all support the player who has the ball."
    },
    {
        "pronoun": "ellos",
        "infinitive": "recuperar",
        "conjugated": "recuperan",
        "situation": "el balón tras una presión intensa.",
        "model": "Ellos recuperan el balón tras una presión intensa.",
        "hint": "They win the ball back after intense pressing."
    }
]

DRIBBLE_QUESTIONS = DRIBBLE_BASE + NEW_DRIBBLE_QUESTIONS
dribble_current = None
dribble_score = 0
dribble_attempts = 0


# =========================================================
# 3. gTTS helper
# =========================================================
def play_spanish_tts(text: str):
    tmp_name = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            tmp_name = fp.name
            tts = gTTS(text=text, lang="es")
            tts.save(tmp_name)
        playsound(tmp_name)
    except Exception as e:
        print("gTTS error:", e)
        messagebox.showwarning(
            "Error de audio",
            "No se pudo reproducir el audio (gTTS). Revisa tu conexión a internet."
        )
    finally:
        if tmp_name and os.path.exists(tmp_name):
            try:
                os.remove(tmp_name)
            except Exception:
                pass


# =========================================================
# 4. ROOT + NOTEBOOK
# =========================================================
root = tk.Tk()
root.title("🇲🇽 Español Fútbol – Entrenamiento + Modo Regate (gTTS)")
root.configure(bg=BG_COLOR)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=5, pady=5)

frame_train = tk.Frame(notebook, bg=BG_COLOR)
frame_dribble = tk.Frame(notebook, bg=BG_COLOR)

notebook.add(frame_train, text="Modo Entrenamiento")
notebook.add(frame_dribble, text="Modo Regate")


# =========================================================
# 5. MODO ENTRENAMIENTO (dribble-like)
# =========================================================
def update_train_view():
    q = TRAIN_QUESTIONS[train_index]
    lbl_train_num.config(
        text=f"Pregunta {train_index + 1} / {len(TRAIN_QUESTIONS)}   "
             f"Correctas: {train_correct} / {train_attempts}"
    )
    if show_train_text:
        lbl_train_text.config(text=q["text"])
    else:
        lbl_train_text.config(text="(Texto oculto – escucha o muestra la pista)")

    txt_train_answer.delete("1.0", tk.END)
    lbl_train_feedback.config(text="", fg="black")
    lbl_train_hint.config(text="", fg="#333333")

def speak_train_question():
    q = TRAIN_QUESTIONS[train_index]
    full = f"Pregunta {train_index + 1}. {q['text']}"
    play_spanish_tts(full)

def speak_train_answer():
    ans = txt_train_answer.get("1.0", tk.END).strip()
    if not ans:
        messagebox.showwarning("Sin respuesta", "Escribe tu frase antes de reproducirla.")
        return
    play_spanish_tts(f"Tu respuesta es: {ans}")

def next_train():
    global train_index
    train_index = (train_index + 1) % len(TRAIN_QUESTIONS)
    update_train_view()

def prev_train():
    global train_index
    train_index = (train_index - 1) % len(TRAIN_QUESTIONS)
    update_train_view()

def toggle_train_text():
    global show_train_text
    show_train_text = not show_train_text
    btn_train_toggle.config(
        text="Ocultar texto" if show_train_text else "Mostrar texto",
        bg=ACCENT if show_train_text else BTN_COLOR
    )
    update_train_view()

def show_train_hint():
    q = TRAIN_QUESTIONS[train_index]
    lbl_train_hint.config(
        text=f"Modelo: {q['model']}\nHint (EN): {q['hint']}",
        fg="#333333"
    )

def save_train_answer():
    ans = txt_train_answer.get("1.0", tk.END).strip()
    if not ans:
        messagebox.showwarning("Sin respuesta", "Escribe tu frase antes de guardar.")
        return
    q = TRAIN_QUESTIONS[train_index]
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"---\n"
        f"Pregunta {train_index + 1} / {len(TRAIN_QUESTIONS)}\n"
        f"Hora: {ts}\n"
        f"Enunciado: {q['text']}\n"
        f"Modelo: {q['model']}\n"
        f"Respuesta: {ans}\n"
    )
    with open(answers_file, "a", encoding="utf-8") as f:
        f.write(entry)
    lbl_train_feedback.config(
        text="Respuesta guardada.",
        fg=MEX_GREEN
    )

def clear_train_answer():
    txt_train_answer.delete("1.0", tk.END)
    lbl_train_feedback.config(text="Respuesta borrada.", fg=ACCENT)

def check_train_answer(event=None):
    global train_correct, train_attempts
    ans = txt_train_answer.get("1.0", tk.END).strip().lower()
    if not ans:
        messagebox.showwarning("Sin respuesta", "Escribe tu frase antes de comprobar.")
        return
    q = TRAIN_QUESTIONS[train_index]
    pron = q["pronoun"]
    conj = q["conjugated"]

    train_attempts += 1
    ok_pron = pron in ans
    ok_verb = conj in ans

    if ok_pron and ok_verb:
        train_correct += 1
        lbl_train_feedback.config(
            text="✅ Muy bien, pronombre y verbo correctos.",
            fg="green"
        )
    else:
        lbl_train_feedback.config(
            text=f"❌ Algo falla.\nModelo: {q['model']}",
            fg="red"
        )

    lbl_train_num.config(
        text=f"Pregunta {train_index + 1} / {len(TRAIN_QUESTIONS)}   "
             f"Correctas: {train_correct} / {train_attempts}"
    )

# --- build entrenamiento UI ---
lbl_train_num = tk.Label(
    frame_train,
    text="",
    font=("Helvetica", 14, "bold"),
    bg=BG_COLOR,
    fg=MEX_GREEN
)
lbl_train_num.pack(pady=10)

lbl_train_text = tk.Label(
    frame_train,
    text="",
    font=("Helvetica", 12),
    bg=BG_COLOR,
    fg="black",
    wraplength=550,
    justify="center"
)
lbl_train_text.pack(padx=20, pady=10)

frame_train_btns = tk.Frame(frame_train, bg=BG_COLOR)
frame_train_btns.pack(pady=5)

btn_train_prev = tk.Button(
    frame_train_btns,
    text="⏮ Anterior",
    width=12,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=prev_train
)
btn_train_prev.grid(row=0, column=0, padx=5, pady=5)

btn_train_speak = tk.Button(
    frame_train_btns,
    text="🔊 Pregunta",
    width=14,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=speak_train_question
)
btn_train_speak.grid(row=0, column=1, padx=5, pady=5)

btn_train_speak_ans = tk.Button(
    frame_train_btns,
    text="🔊 Mi respuesta",
    width=14,
    bg=MEX_RED,
    fg=BTN_TEXT,
    command=speak_train_answer
)
btn_train_speak_ans.grid(row=0, column=2, padx=5, pady=5)

btn_train_next = tk.Button(
    frame_train_btns,
    text="Siguiente ⏭",
    width=12,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=next_train
)
btn_train_next.grid(row=0, column=3, padx=5, pady=5)

btn_train_toggle = tk.Button(
    frame_train,
    text="Mostrar texto",
    width=16,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=toggle_train_text
)
btn_train_toggle.pack(pady=5)

lbl_train_answer = tk.Label(
    frame_train,
    text="Escribe tu frase en español:",
    font=("Helvetica", 12),
    bg=BG_COLOR,
    fg="black"
)
lbl_train_answer.pack(pady=(15, 5))

txt_train_answer = tk.Text(frame_train, height=4, width=70, font=("Helvetica", 11))
txt_train_answer.pack(padx=20, pady=5)
txt_train_answer.bind("<Return>", check_train_answer)

frame_train_bottom = tk.Frame(frame_train, bg=BG_COLOR)
frame_train_bottom.pack(pady=5)

btn_train_check = tk.Button(
    frame_train_bottom,
    text="✅ Comprobar",
    width=14,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=check_train_answer
)
btn_train_check.grid(row=0, column=0, padx=5, pady=5)

btn_train_hint = tk.Button(
    frame_train_bottom,
    text="🔍 Mostrar pista",
    width=16,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=show_train_hint
)
btn_train_hint.grid(row=0, column=1, padx=5, pady=5)

btn_train_save = tk.Button(
    frame_train_bottom,
    text="💾 Guardar respuesta",
    width=18,
    bg=MEX_GREEN,
    fg=MEX_WHITE,
    command=save_train_answer
)
btn_train_save.grid(row=0, column=2, padx=5, pady=5)

btn_train_clear = tk.Button(
    frame_train_bottom,
    text="🧹 Limpiar",
    width=10,
    bg=MEX_RED,
    fg=MEX_WHITE,
    command=clear_train_answer
)
btn_train_clear.grid(row=0, column=3, padx=5, pady=5)

lbl_train_feedback = tk.Label(
    frame_train,
    text="",
    font=("Helvetica", 11),
    bg=BG_COLOR,
    fg="black",
    wraplength=550,
    justify="center"
)
lbl_train_feedback.pack(padx=20, pady=10)

lbl_train_hint = tk.Label(
    frame_train,
    text="",
    font=("Helvetica", 10),
    bg=BG_COLOR,
    fg="#333333",
    wraplength=550,
    justify="center"
)
lbl_train_hint.pack(padx=20, pady=(0, 10))

update_train_view()


# =========================================================
# 6. MODO REGATE
# =========================================================
def pick_new_dribble():
    global dribble_current
    dribble_current = random.choice(DRIBBLE_QUESTIONS)
    pron = dribble_current["pronoun"]
    inf = dribble_current["infinitive"]
    sit = dribble_current["situation"]
    lbl_dribble_prompt.config(
        text=f"Pronombre: {pron} | Verbo: {inf}\nSituación: {sit}"
    )
    entry_dribble_answer.delete(0, tk.END)
    lbl_dribble_feedback.config(text="", fg="black")
    lbl_dribble_hint.config(text="")
    update_dribble_score()

def update_dribble_score():
    lbl_dribble_score.config(
        text=f"Defensas superadas: {dribble_score} / {dribble_attempts}"
    )

def speak_dribble_prompt():
    if not dribble_current:
        return
    pron = dribble_current["pronoun"]
    inf = dribble_current["infinitive"]
    sit = dribble_current["situation"]
    text = f"Pronombre: {pron}. Verbo: {inf}. Situación: {sit}"
    play_spanish_tts(text)

def speak_dribble_answer():
    ans = entry_dribble_answer.get().strip()
    if not ans:
        messagebox.showwarning("Sin respuesta", "Escribe tu frase antes de reproducirla.")
        return
    play_spanish_tts(f"Tu respuesta es: {ans}")

def check_dribble(event=None):
    global dribble_score, dribble_attempts
    if not dribble_current:
        return
    ans = entry_dribble_answer.get().strip().lower()
    if not ans:
        messagebox.showwarning("Sin respuesta", "Escribe tu frase antes de disparar.")
        return

    pron = dribble_current["pronoun"]
    conj = dribble_current["conjugated"]
    model = dribble_current["model"]

    dribble_attempts += 1
    ok_pron = pron in ans
    ok_verb = conj in ans

    if ok_pron and ok_verb:
        dribble_score += 1
        lbl_dribble_feedback.config(
            text="✅ ¡Regate perfecto! Pronombre y verbo correctos.",
            fg="green"
        )
    else:
        lbl_dribble_feedback.config(
            text=f"❌ Te han quitado el balón.\nModelo: {model}",
            fg="red"
        )

    update_dribble_score()

def show_dribble_hint():
    if not dribble_current:
        return
    model = dribble_current["model"]
    hint = dribble_current.get("hint")
    if hint:
        lbl_dribble_hint.config(
            text=f"Modelo: {model}\nHint (EN): {hint}",
            fg="#333333"
        )
    else:
        lbl_dribble_hint.config(
            text=f"Modelo: {model}",
            fg="#333333"
        )

# --- build dribble UI ---
lbl_dribble_title = tk.Label(
    frame_dribble,
    text="⚽ Modo Regate – Pronombres y verbos",
    font=("Helvetica", 14, "bold"),
    bg=BG_COLOR,
    fg=MEX_GREEN
)
lbl_dribble_title.pack(pady=10)

lbl_dribble_prompt = tk.Label(
    frame_dribble,
    text="Pulsa 'Nueva jugada' para empezar.",
    font=("Helvetica", 12),
    bg=BG_COLOR,
    fg="black",
    wraplength=550,
    justify="center"
)
lbl_dribble_prompt.pack(padx=20, pady=10)

entry_dribble_answer = tk.Entry(frame_dribble, width=70, font=("Helvetica", 11))
entry_dribble_answer.pack(padx=20, pady=5)
entry_dribble_answer.bind("<Return>", check_dribble)

frame_dribble_btns = tk.Frame(frame_dribble, bg=BG_COLOR)
frame_dribble_btns.pack(pady=5)

btn_dribble_speak = tk.Button(
    frame_dribble_btns,
    text="🔊 Pregunta (Regate)",
    width=18,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=speak_dribble_prompt
)
btn_dribble_speak.grid(row=0, column=0, padx=5, pady=5)

btn_dribble_speak_ans = tk.Button(
    frame_dribble_btns,
    text="🔊 Mi respuesta",
    width=14,
    bg=MEX_RED,
    fg=BTN_TEXT,
    command=speak_dribble_answer
)
btn_dribble_speak_ans.grid(row=0, column=1, padx=5, pady=5)

btn_dribble_check = tk.Button(
    frame_dribble_btns,
    text="✅ Disparar (Comprobar)",
    width=20,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=check_dribble
)
btn_dribble_check.grid(row=1, column=0, padx=5, pady=5)

btn_dribble_new = tk.Button(
    frame_dribble_btns,
    text="➡ Nueva jugada",
    width=14,
    bg=ACCENT,
    fg=BTN_TEXT,
    command=pick_new_dribble
)
btn_dribble_new.grid(row=1, column=1, padx=5, pady=5)

btn_dribble_hint = tk.Button(
    frame_dribble,
    text="🔍 Mostrar pista",
    width=16,
    bg=BTN_COLOR,
    fg=BTN_TEXT,
    command=show_dribble_hint
)
btn_dribble_hint.pack(pady=5)

lbl_dribble_feedback = tk.Label(
    frame_dribble,
    text="",
    font=("Helvetica", 11),
    bg=BG_COLOR,
    fg="black",
    wraplength=550,
    justify="center"
)
lbl_dribble_feedback.pack(padx=20, pady=10)

lbl_dribble_hint = tk.Label(
    frame_dribble,
    text="",
    font=("Helvetica", 10),
    bg=BG_COLOR,
    fg="#333333",
    wraplength=550,
    justify="center"
)
lbl_dribble_hint.pack(padx=20, pady=(0, 10))

lbl_dribble_score = tk.Label(
    frame_dribble,
    text="Defensas superadas: 0 / 0",
    font=("Helvetica", 11, "bold"),
    bg=BG_COLOR,
    fg=MEX_GREEN
)
lbl_dribble_score.pack(pady=(0, 10))

pick_new_dribble()


# =========================================================
# 7. CLOSE HANDLER
# =========================================================
def on_close():
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()
