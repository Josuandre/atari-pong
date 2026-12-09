
import turtle
import time
import random

ventana = turtle.Screen()
ventana.title("Atari Pong")
ventana.bgcolor("black")
ventana.setup(800, 600)
ventana.tracer(0)

modo = ventana.numinput(
    "Modo de juego",
    "1. Contra la computadora\n2. Dos jugadores",
    default=1, minval=1, maxval=2
)

if modo not in (1, 2):
    ventana.bye()
    raise SystemExit

velocidad_pc = 0

if modo == 1:
    dificultad = ventana.numinput(
        "Dificultad",
        "1. Facil\n2. Normal\n3. Dificil",
        default=2, minval=1, maxval=3
    )

    if dificultad not in (1, 2, 3):
        ventana.bye()
        raise SystemExit

    if dificultad == 1:
        velocidad_pc = 1
    elif dificultad == 2:
        velocidad_pc = 2
    else:
        velocidad_pc = 3

velocidad = ventana.numinput(
    "Velocidad de la pelota",
    "1. Lenta\n2. Media\n3. Rapida",
    default=2, minval=1, maxval=3
)

if velocidad not in (1, 2, 3):
    ventana.bye()
    raise SystemExit

if velocidad == 1:
    rapidez = 3
elif velocidad == 2:
    rapidez = 5
else:
    rapidez = 7

def crear_paleta(x):
    paleta = turtle.Turtle()
    paleta.speed(0)
    paleta.shape("square")
    paleta.color("white")
    paleta.shapesize(5, 1)
    paleta.penup()
    paleta.goto(x, 0)
    return paleta

paleta_a = crear_paleta(-350)
paleta_b = crear_paleta(350)

pelota = turtle.Turtle()
pelota.speed(0)
pelota.shape("circle")
pelota.color("white")
pelota.penup()
pelota.goto(0, 0)

dx = rapidez
dy = rapidez * 0.8

puntos_a = 0
puntos_b = 0

marcador = turtle.Turtle()
marcador.hideturtle()
marcador.color("white")
marcador.penup()
marcador.goto(0, 250)

def actualizar_marcador():
    marcador.clear()
    marcador.write(
        f"{puntos_a}          {puntos_b}",
        align="center",
        font=("Courier", 30, "bold")
    )

actualizar_marcador()

def subir_a():
    if paleta_a.ycor() < 240:
        paleta_a.sety(paleta_a.ycor() + 20)

def bajar_a():
    if paleta_a.ycor() > -240:
        paleta_a.sety(paleta_a.ycor() - 20)

def subir_b():
    if paleta_b.ycor() < 240:
        paleta_b.sety(paleta_b.ycor() + 20)

def bajar_b():
    if paleta_b.ycor() > -240:
        paleta_b.sety(paleta_b.ycor() - 20)

jugando = True

def salir():
    global jugando
    jugando = False

ventana.listen()
ventana.onkeypress(subir_a, "w")
ventana.onkeypress(bajar_a, "s")
ventana.onkeypress(salir, "Escape")

if modo == 2:
    ventana.onkeypress(subir_b, "Up")
    ventana.onkeypress(bajar_b, "Down")

try:
    while jugando and puntos_a < 5 and puntos_b < 5:
        ventana.update()
        time.sleep(0.01)

        if not jugando:
            break

        pelota.setx(pelota.xcor() + dx)
        pelota.sety(pelota.ycor() + dy)

        # Movimiento automatico de la computadora
        if modo == 1:
            if pelota.ycor() > paleta_b.ycor() + 10:
                if paleta_b.ycor() < 240:
                    paleta_b.sety(paleta_b.ycor() + velocidad_pc)

            elif pelota.ycor() < paleta_b.ycor() - 10:
                if paleta_b.ycor() > -240:
                    paleta_b.sety(paleta_b.ycor() - velocidad_pc)

        # Rebote en los bordes de la ventana
        if pelota.ycor() >= 290:
            pelota.sety(290)
            dy = -dy

        elif pelota.ycor() <= -290:
            pelota.sety(-290)
            dy = -dy

        # Rebote al tocar las paletas
        if 330 <= pelota.xcor() <= 350 and dx > 0:
            if abs(pelota.ycor() - paleta_b.ycor()) <= 60:
                pelota.setx(330)
                dx = -dx

        if -350 <= pelota.xcor() <= -330 and dx < 0:
            if abs(pelota.ycor() - paleta_a.ycor()) <= 60:
                pelota.setx(-330)
                dx = -dx

        # Se suma un punto y la pelota vuelve al centro
        if pelota.xcor() > 390:
            puntos_a += 1
            pelota.goto(0, 0)
            dx = -rapidez
            dy = rapidez * 0.8 * random.choice([-1, 1])
            actualizar_marcador()

        elif pelota.xcor() < -390:
            puntos_b += 1
            pelota.goto(0, 0)
            dx = rapidez
            dy = rapidez * 0.8 * random.choice([-1, 1])
            actualizar_marcador()

    if jugando:
        pelota.hideturtle()

        if puntos_a == 5:
            ganador = "Jugador 1 gana!"
        elif modo == 1:
            ganador = "La computadora gana!"
        else:
            ganador = "Jugador 2 gana!"

        mensaje = turtle.Turtle()
        mensaje.hideturtle()
        mensaje.color("white")
        mensaje.penup()
        mensaje.goto(0, 0)
        mensaje.write(
            ganador,
            align="center",
            font=("Arial", 28, "bold")
        )

        mensaje.goto(0, -50)
        mensaje.write(
            "Presiona ESC para salir",
            align="center",
            font=("Arial", 14, "normal")
        )

        ventana.onkeypress(ventana.bye, "Escape")
        ventana.update()
        ventana.mainloop()

    else:
        ventana.bye()

except turtle.Terminator:
    pass
