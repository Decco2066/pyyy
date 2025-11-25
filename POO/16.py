""" abstraccion"""

class Auto:
    def __init__(self):
        self.motor_encendido = False  # Expuesto directamente

mi_auto = Auto()
print("¿Motor encendido?", mi_auto.motor_encendido)

# El usuario debe cambiar el estado manualmente:
mi_auto.motor_encendido = True  # Cambiando directamente el atributo
print("¿Motor encendido?", mi_auto.motor_encendido)

# Ahora debe saber que puede conducir:
if mi_auto.motor_encendido:
    print("Conduciendo...")
else:
    print("No puedes conducir.")