def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Copias por género
2. Búsqueda de libros por rango de multa
3. Actualizar multa de libro
4. Agregar libro
5. Eliminar libro
6. Salir
=====================================""")
def leer_op():
    while True:
        try:
            op = int(input("ingrese una opción:"))
        except ValueError:
            print("Error: debe ser un número.")
        else:
            if op >=1 and op <=6:
                return op
            else:
                print("Error: debe ser un número entre 1 y 6.")
def validar_titulo(titulo):
    if titulo.strip() != "":
        return False
    else:
        return True
def validar_autor(autor):
    if autor.strip() != "":
        return False
    else:
        return True
def validar_genero(genero):
    if genero.strip() != "":
        return False
    else:
        return True
def validar_año(año):
    if año >0:
        return True
    else:
        return False
def validar_editorial(editorial):
    if editorial.strip() != "":
        return False
    else:
        return True
def validar_precio_multa(multa):
    if multa >0:
        return True
    else:
        return False
def copias_disponibles(copias):
    if copias >=0:
        return True
    else:
        return False
def validar_novedad(novedad):
    return novedad.lower() in ['s','n']
libros = {
'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],
}
prestamos = {
'L001': [500, 4],
'L002': [700, 0],
'L003': [300, 10],
'L004': [400, 2],
'L005': [600, 1],
'L006': [350, 6],
}
def copias_genero(genero):
    total_copias= 0
    genero_busqueda = genero.lower()
    for codigo, datos in libros.items():
        if datos[2].lower() == genero_busqueda:
            total_copias += prestamos[codigo][1]
    print(f"El total de copias disponibles es: {total_copias}")
def busqueda_multa(multa_min, multa_max):
    resultados = []
    for codigo, datos_prestamo in prestamos.items():
        precio_multa = datos_prestamo
        copias = datos_prestamo[1]
        if multa_min <= precio_multa <= multa_max and copias >0:
            titulo = codigo[0]
            resultados.append(f"{titulo}--{codigo}")
    if resultados:
        resultados.sort()
        print(f"los libros encontrados son: {resultados}")
    else:
        print("No hay libros en ese rango de multas.")
def buscar_codigo(codigo):
    return codigo.upper() in libros
def actualizar_multa(codigo, nueva_multa):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        prestamos[codigo] = nueva_multa
        return True
def agregar_libro(codigo, titulo, autor, genero, año, editorial, novedad,multa,copias):
    while True:
        codigo = codigo.upper()
        if codigo in libros:
            return False
        try:
            titulo = input("Ingrese titulo:")
        except ValueError:
            print("Error: debe ser una palabra.")
        else:
            if not validar_titulo(titulo):
                print("Error:No debe llevar espacios vacios.")
                return
        try:
            autor = input("Ingrese autor: ")
        except ValueError:
            print("Error:Deben ser palabras.")
        else:
            if not validar_autor(autor):
                print("Error:No debe llevar espacios vacios.")
                return
        try:
            genero = input("Ingrese genero del libro:")
        except ValueError:
            print("Error:Deben ser palabras.")
        else:
            if not validar_genero(genero):
                print("Error:No debe llevar espacios vacios.")
                return
        try:
            año = int(input("Ingrese año de publicación: "))
        except ValueError:
            print("Error:E año debe ser un número entero.")
        else:
            if not validar_año(año):
                print("Error:Debe ser un número mayor a 0.")
                return
        try:
            editorial = input("Ingrese editorial: ")
        except ValueError:
            print("Error:Debe ser una palabra.")
        else:
            if not validar_editorial(editorial):
                print("Error:No debe llevar espacios vacios.")
                return
        try:
            novedad = input("Es novedad (s/n): ")
        except ValueError:
            print("Error:Debe ser una letra")
        else:
            if not validar_novedad(novedad):
                print("Error: la novedad debe ser s o n.")
                return
        try:
            multa = int(input("Ingrese precio de multa: "))
        except ValueError:
            print("Error:La multa debe ser un número entero.")
        else:
            if not validar_precio_multa(multa):
                print("Error:La multa debe ser mayor a 0.")
                return
        try:
            copias = int(input("Ingrese copias disponibles: "))
        except ValueError:
            print("Error: Las copias deben ser un numero entero.")
        else:
            if not copias_disponibles(copias):
                print("Error:El numero de copias debe ser mayor o igual a 0.")
                return
def eliminar_libro(codigo):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        libros.pop(codigo)
        print("Libro eliminado")
    else:
        print("El codigo no existe.")
def main():
    libros=[]
    prestamos=[]
    while True:
        mostrar_menu()
        op = leer_op()
        match op:
            case 1:
                genero = input("Ingrese genero a consultar: ").upper()
                copias_genero(genero)
            case 2:
                min = int(input("Ingrese multa minima: "))
                max = int(input("Ingrese multa maxima: "))
                busqueda_multa(min,max)
            case 3:
                codigo = input("Ingrese codigo del libro: ")
                multa = int(input("Ingrese nueva multa: "))
                actualizar_multa(codigo,multa)
            case 4:
                agregar_libro(libros)
            case 5:
                codigo = input("Ingrese codigo del libro a eliminar: ")
                eliminar_libro(codigo)
            case 6:
                print("Programa finalizado.")
                break
main()