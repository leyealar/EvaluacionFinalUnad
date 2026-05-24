# Nombre: Leidy Alvarez
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# Grupo: 213022A_2201
# Código Fuente: Ejercicio Problema 4
# Matriz de la videoteca
videoteca = [
    ["Interestelar", 2014, 9, "Ciencia Ficcion"],
    ["Avatar", 2009, 8, "Accion"],
    ["Encanto", 2021, 8, "Animacion"],
    ["Titanic", 1997, 9, "Drama"],
    ["The Batman", 2022, 8, "Accion"],
    ["Coco", 2017, 9, "Animacion"],
    ["Duna", 2021, 8, "Ciencia Ficcion"]
]

# Función
# Esta función recorre cada fila de la matriz y cuenta los títulos que cumplen
# estos dos criterios:
# 1) La calificación es mayor o igual a la calificación mínima.
# 2) El año de lanzamiento es mayor o igual al año límite.
def contar_titulos(matriz, calificacion_minima, anio_limite):

    contador = 0

    for titulo in matriz:

        if titulo[2] >= calificacion_minima and titulo[1] >= anio_limite:

            contador += 1

            print("Título:", titulo[0])
            print("Año:", titulo[1])
            print("Calificación:", titulo[2])
            print("----------------------")

    return contador


# Datos de prueba   
calificacion = 8
anio = 2015

resultado = contar_titulos(videoteca, calificacion, anio)

# Imprime la cantidad total de títulos que cumplen los criterios
print("Cantidad de títulos que cumplen los criterios:", resultado)