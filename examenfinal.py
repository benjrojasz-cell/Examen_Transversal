libros = {
    'L001': ['Sombras del Sur','A. Rojas','novela', 2019, 'AndesPress', False],
    'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023,'CodeBooks', True],
    'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral',False],
    'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015,'Cronos', False],
    'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021,'Orión', True],
    'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores',False]
}
prestamos = {
    'L001': [500, 4],
    'L002': [700, 0],
    'L003': [300, 10],
    'L004': [400, 2],
    'L005': [600, 1],
    'L006': [350, 6]
}

def menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1.- copias por genero")
        print("2.- busqueda de libros por rango de multa")
        print("3.- actualizar multa de libro")
        print("4.- agregar libro")
        print("5.- eliminar libro")
        print("6.- salir")
        print("====================================")

        try:
            opcion = int(input("ingrese opcion: "))
        except ValueError:
            print("debe ingresar numero entero")
            continue


        if opcion == 1:
            copiar_genero()
        elif opcion == 2:
            buscar_multa()
        elif opcion == 3:
            actualizar_multa()
        elif opcion == 4:
            agregar_libro()
        elif opcion == 5:
            eliminar_libro()
        elif opcion == 6:
            print("programa finalizado.")
            break
        else:
            print("opcion no valida")

def copiar_genero():
    genero = input("ingrese genero: ").lower()
    total = 0
    for codigo in libros:
        if libros[codigo][2].lower() == genero:
            total += prestamos[codigo][1]
    print("el total de copias disponibles es: ", total)

def buscar_multa():
    while True:
        try:
            multa_min = int(input("ingrese multa minima: "))
            break
        except ValueError:
            print("debe ingresar valores entero")
    
    while True:
        try:
            multa_max = int(input("ingrese multa maxima: "))
            break
        except ValueError:
            print("debe ingresar valores enteros")
    
    encontrados = []
    for codigo in prestamos:
        multa = prestamos[codigo][0]
        if multa_min <= multa <= multa_max:
            encontrados.append(libros[codigo][0] + "-" + codigo)
    print("los libros encontrados son: ", encontrados)

def actualizar_multa():
    continuar = "s"
    while continuar.lower() == "s":
        codigo = input("ingrese codigo del libro: ").upper()
        try:
            nueva_multa = int(input("ingrese nueva multa: "))
        except ValueError:
            print("debe ingresar valores anteriores")
            continue
        if codigo in prestamos:
            prestamos[codigo][0] = nueva_multa
            print("multa actualizada")
        else:
            print("el codigo no existe")
            continuar = input("desea actualizar otra multa? (s/n)")
def agregar_libro():
    codigo = input("ingrese codigo del libro: ").upper()
    if codigo in libros:
        print("el codigo ya existe")
        return
    titulo = input("ingrese titulo: ")
    autor = input("ingrese autor: ")
    genero = input("ingresar genero: ")

    while True:
        try:
            anio = int(input("ingrese año de la publicacion: "))
            if anio > 0:
                break
        except ValueError:
            pass
        print("debe ingresar un numero entero mayor que cero")
    editorial = input("ingrese editorial: ")
    novedad = input("es novedad? (s/n): ").lower()
    
    if novedad == "s":
        novedad = True
    else:
        novedad = False
    
    while True:
        try:
            multa = int(input("ingrese precio de multa: "))
            if multa > 0:
                break
        except ValueError:
            pass
        print("debe ingresar un numero entero mayor que cero")
    while True:
        try:
            copias = int(input("ingrese copias disponibles: "))
            if copias == 0:
                break
        except ValueError:
            pass
        print("debe ingresar un numero entero mayor o igual a cero")
    libros[codigo] = [titulo, autor, genero, anio, editorial, novedad]
    prestamos[codigo] = [multa, copias]
    print("libro agregado")

def eliminar_libro():
    codigo = input("ingrse codigo del libro: ").upper()
    if codigo in libros:
        del libros[codigo]
        del prestamos[codigo]
        print("libros eliminados")
    else:
        print("el codigo no existe")
menu()