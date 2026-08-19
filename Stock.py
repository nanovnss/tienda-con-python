def stock():
    print("Existencia de productos en StockX")
    print("1. Laptop")
    print("2. Pc")
    print("3. Mouse")
    print("4. Teclado")
    print("5. Monitor")
    print("6. Salir")

    opcion = input ("Elige una opcion:")
    if opcion == "1":
        print("Laptop: 10 en stock")
    elif opcion == "2":
        print("Pc: 23 en stock")
    elif opcion ==  "3":
        print("Mouse: 50 en stock")
    elif opcion == "4":
        print("Teclados: 30 en stock")
    elif opcion == "5":
        print("Monitores: 15 en stock")
    elif opcion == "6":
        print("Gracias por usar StockX, hasta luego.")
    
