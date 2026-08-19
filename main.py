#ver productos
#buscar productos
# comprar productos 
#salir\

from Stock import stock
from comprar import compra 



def main():
    bolsa = []
    productos = ["laptop", "pc", "mouse", "teclado", "monitor"]
    while True:
        print("Bienvenido al StockX")
        print("1. Ver productos")
        print("2. Comprar productos")
        print("3. Salir")

        opcion = input("Elige una opcion:    ")

        if opcion == "1":
            stock()

        elif opcion == "2":
            #logica de compra de productos
            compra(bolsa)
            while True:
                print("Productos en tu bolsa: " + str(bolsa), "Deseas pagar? (si/no): ")
                if input == "si":
                    print("checkout")
                else:
                    break
                
                

        
        elif opcion == "3":
            print("Gracias por usar StockX, vuelva pronto!")

    

            break

main()