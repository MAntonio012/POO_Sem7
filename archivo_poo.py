class Persona:
    """
    Clase Persona.
    Representa a un estudiante.
    """

    def __init__(self, nombre, edad):
        """
        Constructor:
        Inicializa los atributos del objeto Persona.
        Se ejecuta automáticamente al crear el objeto.
        """
        self.nombre = nombre
        self.edad = edad
        print(f"Persona creada: {self.nombre}, {self.edad} años.")

    def mostrar_datos(self):
        """
        Muestra los datos del estudiante.
        """
        print(f"Nombre del estudiante: {self.nombre}")
        print(f"Edad: {self.edad}")

    def __del__(self):
        """
        Destructor:
        Se ejecuta cuando el objeto es eliminado o el programa finaliza.
        """
        print(f"Persona eliminada: {self.nombre}")


class Curso:
    """
    Clase Curso.
    Representa una materia.
    """

    def __init__(self, nombre_curso):
        """
        Constructor:
        Inicializa el atributo nombre del curso.
        """
        self.nombre_curso = nombre_curso
        print(f"Curso creado: {self.nombre_curso}")

    def mostrar_curso(self):
        """
        Muestra el nombre del curso.
        """
        print(f"Curso: {self.nombre_curso}")

    def __del__(self):
        """
        Destructor del curso.
        """
        print(f"Curso eliminado: {self.nombre_curso}")


class Universidad:
    """
    Clase Universidad.
    Relaciona al estudiante con su curso.
    """

    def __init__(self, nombre_universidad, estudiante, curso):
        """
        Constructor:
        Inicializa los atributos de la universidad.
        """
        self.nombre_universidad = nombre_universidad
        self.estudiante = estudiante
        self.curso = curso
        print(f"Universidad creada: {self.nombre_universidad}")

    def mostrar_informacion(self):
        """
        Muestra la información completa del estudiante.
        """
        print("\n--- Información Académica ---")
        print(f"Universidad: {self.nombre_universidad}")
        self.estudiante.mostrar_datos()
        self.curso.mostrar_curso()

    def __del__(self):
        """
        Destructor de la universidad.
        """
        print(f"Universidad eliminada: {self.nombre_universidad}")


# Programa principal
if __name__ == "__main__":
    estudiante = Persona("Miguel Palma", 19)
    curso = Curso("Programación Orientada a Objetos (POO)")
    universidad = Universidad("Universidad Estatal Amazónica", estudiante, curso)

    universidad.mostrar_informacion()