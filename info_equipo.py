class Persona:
    def __init__(self, nombre, pais, descripcion):
        self.nombre = nombre
        self.pais = pais
        self.descripcion = descripcion
    def presentar(self):
        print("Nombre: " + self.nombre + " | Pais: " + self.pais + "| descripcion: "+self.descripcion)


nombre = input("NOMBRE: ")
pais = input("PAIS: ")
descripcion = input("DESCRIPCION: ")

info=Persona(nombre, pais, descripcion)
info.presentar()