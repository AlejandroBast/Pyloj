import tkinter as tk
import math
import time


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
        self.anterior = None

class ListaCircularDoble:
    def __init__(self):
        self.cabeza = None

    def agregar(self, valor):
        nuevo = Nodo(valor)
        if not self.cabeza:
            self.cabeza = nuevo
            nuevo.siguiente = nuevo
            nuevo.anterior = nuevo
        else:
            cola = self.cabeza.anterior
            cola.siguiente = nuevo
            nuevo.anterior = cola
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo

    def buscar(self, valor):
        actual = self.cabeza
        while True:
            if actual.valor == valor:
                return actual
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        return None

# Crear lista circular de las 12 horas
horas = ListaCircularDoble()
for i in range(1, 13):
    horas.agregar(i)

# -------------------------
# Interfaz gráfica con Tkintpython3 -m env env

# -------------------------
root = tk.Tk()
root.title("Reloj Circular con Python")
root.configure(bg="#1e1e2f")

canvas = tk.Canvas(root, width=300, height=300, bg="#1e1e2f", highlightthickness=0)
canvas.pack(pady=10)

label_hora = tk.Label(root, font=("Arial", 18, "bold"), fg="white", bg="#1e1e2f")
label_hora.pack()

label_fecha = tk.Label(root, font=("Arial", 12), fg="#9ef", bg="#1e1e2f")
label_fecha.pack()

# -------------------------
# Dibujo del reloj
# -------------------------
def dibujar_reloj():
    canvas.delete("all")
    canvas.create_oval(20, 20, 280, 280, outline="#9ef", width=4)

    # Dibujar las marcas (usando la lista circular)
    actual = horas.cabeza
    for i in range(12):
        angulo = i * math.pi / 6
        x1 = 150 + 100 * math.sin(angulo)
        y1 = 150 - 100 * math.cos(angulo)
        x2 = 150 + 120 * math.sin(angulo)
        y2 = 150 - 120 * math.cos(angulo)
        canvas.create_line(x1, y1, x2, y2, fill="#9ef", width=3)
        # Mostrar el número de la hora
        x_num = 150 + 85 * math.sin(angulo)
        y_num = 150 - 85 * math.cos(angulo)
        canvas.create_text(x_num, y_num, text=str(actual.valor), fill="white", font=("Arial", 10, "bold"))
        actual = actual.siguiente

    # Hora actual
    t = time.localtime()
    hora = t.tm_hour % 12 or 12
    minuto = t.tm_min
    segundo = t.tm_sec

    # Buscar nodo correspondiente
    nodo_hora = horas.buscar(hora)
    indice_hora = hora - 1

    # Calcular ángulos
    ang_hora = (indice_hora + minuto / 60) * 30
    ang_minuto = (minuto + segundo / 60) * 6
    ang_segundo = segundo * 6

    # Función auxiliar para coordenadas
    def coord(longitud, angulo):
        rad = math.radians(angulo)
        return 150 + longitud * math.sin(rad), 150 - longitud * math.cos(rad)

    # Dibujar manecillas
    xh, yh = coord(60, ang_hora)
    xm, ym = coord(90, ang_minuto)
    xs, ys = coord(110, ang_segundo)

    canvas.create_line(150, 150, xh, yh, width=6, fill="white")
    canvas.create_line(150, 150, xm, ym, width=3, fill="#9ef")
    canvas.create_line(150, 150, xs, ys, width=1.5, fill="red")

    # Mostrar hora digital y fecha
    label_hora.config(text=time.strftime("%H:%M:%S"))
    label_fecha.config(text=time.strftime("%A, %d %B %Y"))

    root.after(1000, dibujar_reloj)

dibujar_reloj()
root.mainloop()