""" Modulo Limpiar pantalla """
# Importar liberarlas
import os
# Funcion limpiar_pantalla
def limpiar_pantalla():
    if os.name == 'nt': # Para Windows
        os.system('cls')
    else: # Para Unix/Linux/Mac
        os.system('clear')