import sys
import os

# Asegurar que el directorio raíz está en el path para las importaciones
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.controllers.main_controller import MainController

if __name__ == "__main__":
    app = MainController()
    app.iniciar()
