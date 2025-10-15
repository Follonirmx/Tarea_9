import tkinter as tk

class CarreraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pista de Carreras 🏎️")
        self.canvas = tk.Canvas(root, width=800, height=600, bg="green")
        self.canvas.pack()

        # Dibujar pista (mínimo 4 curvas)
        self.pista = [
            (100, 500), (700, 500), (700, 100), (100, 100), (100, 500)
        ]
        self.canvas.create_line(self.pista, fill="gray", width=40, smooth=True)
        self.canvas.create_oval(300, 250, 500, 350, fill="black")  # línea central decorativa

        # Dibujar carro
        self.carro = self.canvas.create_rectangle(90, 490, 110, 510, fill="red")
        self.dx = 0
        self.dy = 0

        # Controles
        self.root.bind("<Up>", self.mover_arriba)
        self.root.bind("<Down>", self.mover_abajo)
        self.root.bind("<Left>", self.mover_izquierda)
        self.root.bind("<Right>", self.mover_derecha)

        # Actualizar movimiento
        self.actualizar()

    def mover_arriba(self, event):
        self.dx = 0
        self.dy = -5

    def mover_abajo(self, event):
        self.dx = 0
        self.dy = 5

    def mover_izquierda(self, event):
        self.dx = -5
        self.dy = 0

    def mover_derecha(self, event):
        self.dx = 5
        self.dy = 0

    def actualizar(self):
        self.canvas.move(self.carro, self.dx, self.dy)
        self.root.after(50, self.actualizar)

if __name__ == "__main__":
    root = tk.Tk()
    app = CarreraApp(root)
    root.mainloop()
