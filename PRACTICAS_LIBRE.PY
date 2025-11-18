curso = {"materia": "Matemáticas", "profesor": "Luis", "horario": "10:00"}

# 1. Eliminar "horario" usando del
del curso["horario"]
# 2. Eliminar "profesor" usando pop() y guardar su valor
profesor_eliminado = curso.pop("profesor")

# 3. Imprimir el diccionario y la variable
print(curso)
print(profesor_eliminado)
           