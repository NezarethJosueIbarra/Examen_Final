class Persona:
    def __init__(self, nombre, pais, descripcion):
        self.nombre = nombre
        self.pais = pais
        self.descripcion = descripcion

    def presentar(self):
        return f"Hola, soy {self.nombre} de {self.pais}. {self.descripcion}"

    def saludar(self):
        return f"¡Hola {self.nombre}! Encantado de conocerte."

def solicitar_datos():
    nombre = input("Nombre: ").strip()
    pais = input("País: ").strip()
    descripcion = input("Breve descripción: ").strip()
    return nombre, pais, descripcion

def main():
    n, p, d = solicitar_datos()
    persona = Persona(n, p, d)
    print(persona.presentar())

if __name__ == "__main__":
    main()
