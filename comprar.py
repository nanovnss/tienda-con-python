
def compra(bolsa):
    productos = ["Laptop", "Pc", "mouse", "teclado", "monitor"]
    while True:
        enumerate_productos = list(enumerate(productos, start=1)) #empieza la lista desde 1, sin embargo, el indice de la lista empieza desde 0, por lo que se debe restar 1 al elegir un producto.
        print("productos disponibles en StockX: ")
        for index, producto in enumerate_productos:
            print(f"{index}. {producto}")
        opcion = input("elige una opcion: ")

        try:
            opcion = int(opcion)
            if opcion < 1 or opcion > len(productos):  #correccion de rango
                raise ValueError
            producto_elegido = productos[opcion - 1] #aqui se hace la resta de 1 para que el indice coincida con la lista de productos
            print("Has elegido el producto: " + producto_elegido)
            desea_agregar = input("¿Deseas agregar algo más? (si/no): ")
            bolsa.append(producto_elegido)

            if desea_agregar.lower() == "no":
                print("Productos en tu bolsa: " + str(bolsa))
                break
            elif desea_agregar.lower() == "si":
                continue
            else:
                print("Respuesta no válida. Saliendo.")
                print("Productos en tu bolsa: " + str(bolsa))
                break
        except ValueError:
            print("Opcion Invalida")
            continue
    