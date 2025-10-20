import pygame
import random
import sys

# --- INICIO DE PYGAME ---
pygame.init()

# --- CONFIGURACIÓN DE PANTALLA ---
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapa el objeto - PreHackatón PROA")

# --- COLORES Y FUENTE ---
BLANCO = (255, 255, 255)
fuente = pygame.font.SysFont("Arial", 30)

# --- CARGA DE IMÁGENES ---
try:
    fondo = pygame.image.load("img/fondo.png")
    fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

    jugador = pygame.image.load("img/jugador.png").convert_alpha()
    jugador = pygame.transform.scale(jugador, (80, 100))

    objeto = pygame.image.load("img/objeto.png").convert_alpha()
    objeto = pygame.transform.scale(objeto, (70, 70))

except Exception as e:
    print("Error al cargar las imágenes:", e)
    pygame.quit()
    sys.exit()

# --- POSICIONES INICIALES ---
x_jugador, y_jugador = 360, 450
velocidad_jugador = 10

x_objeto = random.randint(0, ANCHO - 50)
y_objeto = 0
velocidad_objeto = 7

puntaje = 0

# --- CONTROL DE FPS ---
clock = pygame.time.Clock()

# --- BUCLE PRINCIPAL ---
ejecutando = True
while ejecutando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ejecutando = False

    # --- CONTROLES DEL JUGADOR ---
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and x_jugador > 0:
        x_jugador -= velocidad_jugador

import pygame
import random
import sys

# --- INICIO DE PYGAME ---
pygame.init()

# --- CONFIGURACIÓN DE PANTALLA ---
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapa el objeto - PreHackatón PROA")

# --- COLORES Y FUENTE ---
BLANCO = (255, 255, 255)
fuente = pygame.font.SysFont("Arial", 30)

# --- CARGA DE IMÁGENES ---
try:
    fondo = pygame.image.load("img/fondo.png")
    fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

    jugador = pygame.image.load("img/jugador.png").convert_alpha()
    jugador = pygame.transform.scale(jugador, (80, 100))

    objeto = pygame.image.load("img/objeto.png").convert_alpha()
    objeto = pygame.transform.scale(objeto, (70, 70))

except Exception as e:
    print("Error al cargar las imágenes:", e)
    pygame.quit()
    sys.exit()

# --- POSICIONES INICIALES ---
x_jugador, y_jugador = 360, 450
velocidad_jugador = 10

x_objeto = random.randint(0, ANCHO - 50)
y_objeto = 0
velocidad_objeto = 7

puntaje = 0

# --- CONTROL DE FPS ---
clock = pygame.time.Clock()

# --- BUCLE PRINCIPAL ---
ejecutando = True
while ejecutando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ejecutando = False

    # --- CONTROLES DEL JUGADOR ---
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and x_jugador > 0:
        x_jugador -= velocidad_jugador
    if teclas[pygame.K_RIGHT] and x_jugador < ANCHO - 80:
        x_jugador += velocidad_jugador
    if teclas[pygame.K_UP] and y_jugador > 0:
        y_jugador -= velocidad_jugador
    if teclas[pygame.K_DOWN] and y_jugador < ALTO - 100:
        y_jugador += velocidad_jugador

    # --- MOVIMIENTO DEL OBJETO (CAÍDA) ---
    y_objeto += velocidad_objeto
    if y_objeto > ALTO:
        y_objeto = 0
        x_objeto = random.randint(0, ANCHO - 50)

    # --- DETECCIÓN DE COLISIÓN ---
    jugador_rect = pygame.Rect(x_jugador, y_jugador, 80, 100)
    objeto_rect = pygame.Rect(x_objeto, y_objeto, 50, 50)
    if jugador_rect.colliderect(objeto_rect):
        puntaje += 1
        y_objeto = 0
        x_objeto = random.randint(0, ANCHO - 50)

    # --- DIBUJAR ELEMENTOS ---
    pantalla.blit(fondo, (0, 0))
    pantalla.blit(objeto, (x_objeto, y_objeto))
    pantalla.blit(jugador, (x_jugador, y_jugador))

    # Mostrar puntaje
    texto = fuente.render(f"Puntaje: {puntaje}", True, BLANCO)
    pantalla.blit(texto, (10, 10))

    # --- ACTUALIZAR PANTALLA ---
    pygame.display.flip()
    clock.tick(60)

# --- FINAL DEL JUEGO ---
pygame.quit()
sys.exit()
