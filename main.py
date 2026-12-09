from physics.ejecutar import ejecutar_calculos
from gui.gui import iniciar_gui

if __name__ == "__main__":
  resultados = ejecutar_calculos()
  iniciar_gui(resultados)

