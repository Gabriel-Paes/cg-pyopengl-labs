import glfw
from OpenGL.GL import *
import time

if not glfw.init():
    raise Exception("Falha ao iniciali zar GLFW")

glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 2)
glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 1)
# Cria a janela e contex to OpenGL
window = glfw.create_window(800, 600,"Janela (OpenGL 2.1 Legacy)", None, None)
if not window:
    glfw.terminate()
    raise Exception("Não foi possível criar a janela OpenGL Legacy")
glfw.make_context_current(window)

print("Ver são OpenGL:", glGetString(GL_VERSION).decode()) # Ex ibe a ver são do OpenGL (deve ser 2.1)
glClearColor(0.0, 0.0, 0.0, 1.0) # fundo preto
glClear(GL_COLOR_BUFFER_BIT)
glfw.swap_buffers(window)
start = time.time()

while time.time() - start < 10:
    glfw.poll_events()
glfw.terminate()