animals = []
delate = ""
go = True
while go:
    print("1.Crear un nuevo animal")
    print("2.Listar todos los animales")
    print("3.Borrar un animal por ID")
    print("4.Borrar un animal por nombre")
    print("5.borrar todos los animales")
    print("6. Listar un animal por la ID")

    menu = int(input("Ingrese la opción que desea: (1-6) "))



    if menu ==1:
        animal = input("nombre del animal que desea crear : ").lower()
        animals.append(animal)
        print(f"Usted agrego : {animal}")
        go=input("Desea continuar? (si/no)").lower()
        if go != "si":
            go = False

    elif menu ==2:
        print(f"Estos son los animales que hay :")
        print(f"{animals}")
        go=input("Desea continuar? (si/no)").lower()
        if go != "si":
            go = False
    elif menu ==3:
        delate = int(input("Ingrese el ID del animal que quieres borrar :"))
        animals.pop(delate)
        print(f"Acabas de eliminar el animal con este ID {delate}")
        go=input("Desea continuar? (si/no)").lower()
        if go != "si":
            go = False
        
    elif menu==4:
        delate = input("Ingresa el nombre del animal que quieres borrar ")
        animals.remove(delate)
        print(f"Acabas de borrar {delate}")
        go=input("Desea continuar? (si/no)")
        if go != "si":
            go = False
    elif menu ==5:
        animals.clear()
        print("Usted borro toda la lista")
        go=input("Desea continuar? (si/no)")
        if go != "si":
            go = False
        
    elif menu ==6:
        print(f"{animals}")
        prin_animals = int(input("ingrese la posicion que desea imprimir"))
        print(animals[prin_animals])
        go=input("Desea continuar? (si/no)")
        if go != "si":
            go = False

    else:
        print("ERROR, digite de nuevo la opción ")