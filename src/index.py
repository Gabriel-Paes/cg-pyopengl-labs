import glfw
from OpenGL.GL import *
import numpy as np

# Função que cria a matriz de translação
def create_translation_matrix(tx, ty):
    return np.array([
        [1.0, 0.0, 0.0, tx],
        [0.0, 1.0, 0.0, ty],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ], dtype=np.float32)

# Inicializa janela
glfw.init()
glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 2)
glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 1)
window = glfw.create_window(800, 600, "Translação com matriz", None, None)
glfw.make_context_current(window)

x_pos, y_pos = 0.0, 0.0
speed = 0.001

while not glfw.window_should_close(window):
    glfw.poll_events()

    # Teclas
    if glfw.get_key(window, glfw.KEY_LEFT) == glfw.PRESS:
        x_pos -= speed
    if glfw.get_key(window, glfw.KEY_RIGHT) == glfw.PRESS:
        x_pos += speed
    if glfw.get_key(window, glfw.KEY_UP) == glfw.PRESS:
        y_pos += speed
    if glfw.get_key(window, glfw.KEY_DOWN) == glfw.PRESS:
        y_pos -= speed

    # Limpa tela
    glClearColor(0.1, 0.1, 0.1, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

    #Cria e aplica a matriz de translação
    translation_matrix = create_translation_matrix(x_pos, y_pos)
    glLoadMatrixf(translation_matrix.T) # OpenGL usa matriz coluna principal

    #Desenha triángulo
    glBegin(GL_TRIANGLES)
    glColor3f(1, 0, 0)
    glVertex2f(-0.5, -0.5)
    glColor3f(0, 1, 0)
    glVertex2f(0.5, -0.5)
    glColor3f(0, 0, 1)
    glVertex2f(0.0, 0.5)
    glEnd()

    glfw.swap_buffers(window)

glfw.terminate()
