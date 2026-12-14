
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
    if not pausado and not terminado and paleta_a.ycor() < 240:
        paleta_a.sety(paleta_a.ycor() + 20)

def bajar_a():
    if not pausado and not terminado and paleta_a.ycor() > -240:
        paleta_a.sety(paleta_a.ycor() - 20)

def subir_b():
    if not pausado and not terminado and paleta_b.ycor() < 240:
        paleta_b.sety(paleta_b.ycor() + 20)

def bajar_b():
    if not pausado and not terminado and paleta_b.ycor() > -240:
        paleta_b.sety(paleta_b.ycor() - 20)

jugando = True
pausado = False
terminado = False
mensaje = turtle.Turtle()
mensaje.hideturtle()
mensaje.color("white")
mensaje.penup()

# Cambia el estado del juego sin detener la lectura del teclado.
def pausar():
    global pausado
    if not terminado:
        pausado = not pausado
        mensaje.clear()
        if pausado:
            mensaje.goto(0, -40)
            mensaje.write("Pausa - P para continuar", align="center", font=("Arial", 20, "normal"))

# Restablece las posiciones y el marcador para una nueva partida.
def reiniciar():
    global puntos_a, puntos_b, dx, dy, pausado, terminado
    puntos_a = puntos_b = 0
    dx = rapidez
    dy = rapidez * 0.8
    pausado = terminado = False
    paleta_a.sety(0)
    paleta_b.sety(0)
    pelota.goto(0, 0)
    pelota.showturtle()
    mensaje.clear()
    actualizar_marcador()


def salir():
    global jugando
    jugando = False

ventana.listen()
ventana.onkeypress(subir_a, "w")
ventana.onkeypress(bajar_a, "s")
ventana.onkeypress(salir, "Escape")
ventana.onkeypress(pausar, "p")
ventana.onkeypress(reiniciar, "r")

if modo == 2:
    ventana.onkeypress(subir_b, "Up")
    ventana.onkeypress(bajar_b, "Down")

try:
    while jugando:
        ventana.update()
        time.sleep(0.01)

        if not jugando:
            break

        if pausado or terminado:
            continue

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

        if puntos_a == 5 or puntos_b == 5:
            terminado = True
            pelota.hideturtle()
            if puntos_a == 5:
                ganador = "Jugador 1 gana!"
            elif modo == 1:
                ganador = "La computadora gana!"
            else:
                ganador = "Jugador 2 gana!"
            mensaje.goto(0, 0)
            mensaje.write(ganador, align="center", font=("Arial", 28, "bold"))
            mensaje.goto(0, -50)
            mensaje.write("R: reiniciar | ESC: salir", align="center", font=("Arial", 14, "normal"))

    ventana.bye()

except turtle.Terminator:
    pass
