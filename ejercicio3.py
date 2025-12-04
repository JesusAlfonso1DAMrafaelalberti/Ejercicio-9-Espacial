import tkinter as tk

class SimuladorEspacial:
    def __init__(self, cuerpos, estructuras):
        self.root = tk.Tk()
        self.root.title("Simulador Espacial")
        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="black")
        self.canvas.pack(side="left")
        self.info = tk.Label(self.root, text="Info", justify="left")
        self.info.pack(side="right")

        self.cuerpos = cuerpos
        self.estructuras = estructuras

        self.dibujar()

        tk.Button(self.root, text="Avanzar tiempo", command=self.avanzar).pack()

        self.root.mainloop()

    def dibujar(self):
        self.canvas.delete("all")
        for c in self.cuerpos:
            self.canvas.create_oval(c.x-5, c.y-5, c.x+5, c.y+5, fill="blue")
        for e in self.estructuras:
            self.canvas.create_rectangle(e.x-3, e.y-3, e.x+3, e.y+3, fill="red")

    def avanzar(self):
        for c in self.cuerpos: c.avanzarTiempo()
        for e in self.estructuras: e.avanzarTiempo()
        self.dibujar()
