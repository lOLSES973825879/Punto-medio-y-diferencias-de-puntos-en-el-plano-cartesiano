#Programa
#Idea de programa
print("Este programa calcula el punto medio y la diferencia entre dos puntos en el plano cartesiano")

#Variables
x1 = int(input("Ingrese la coordenada x del primer vector: "))
y1 = int(input("Ingrese la coordenada y del primer vector: "))
x2 = int(input("Ingrese la coordenada x del segundo vector: "))
y2 = int(input("Ingrese la coordenada y del segundo vector: "))
operación = input("Ingrese la operación que desea realizar (Punto medio(pm), diferencia(d) ): ")
ses = int
duda = str

def seleccion(x1,y1,x2,y2,operación,ses,duda):
    #Inicio de programa...
    for i in range(100):
        #Inicio del bucle...
        #En caso de diferencia...
        if operación == "d":
            ses = (((x2 - x1)**2) + ((y2 - y1)**2))**0.5
            ses = str(ses)
            print("La diferencia entre los dos puntos es: ", ses)
        
        
        #En caso de punto medio...
        if operación == "pm":
            ses = ((x1 + x2) / 2, (y1 + y2) / 2)
            ses = str(ses)
            print("El punto medio entre los dos puntos es: ", ses)
        
        duda = input("¿Desea realizar otra operación? (si(s)/no(n)): ")
        
        #En caso de que el usuario quiera hacer otra operación...
        if duda == "s":
            x1 = int(input("Ingrese la coordenada x del primer vector: "))
            y1 = int(input("Ingrese la coordenada y del primer vector: "))
            x2 = int(input("Ingrese la coordenada x del segundo vector: "))
            y2 = int(input("Ingrese la coordenada y del segundo vector: "))
            operación = input("Ingrese la operación que desea realizar (Punto medio(pm), diferencia(d) ): ")
            duda = input("¿Desea realizar otra operación? (si(s)/no(n)): ")
        
        #En caso diferente de...
        if duda != "s":
            input(print("Gracias por usar mi programa, presione enter para salir"))
            break
#Función 1

seleccion(x1,y1,x2,y2,operación,ses,duda)