#Proyecto GENDA DE CONTACTOS
#Octavio Alvarez C.

#Listas


lista_contactos = [ ]

def nuevo_contacto(nombre, apellido, telefono): 
    contacto = {
        "id":len(lista_contactos)+1,
        "nombre": nombre,
        "apellido": apellido,        
        "telefono": telefono
    }
    lista_contactos.append(contacto)
    print("\n   ---> Se registró con éxito el contacto. <--- ")
    print("-="*30)
    print("")
    
def funcion_lista_contactos():
    print("\n------ Lista de contactos -----")
    for contacto in lista_contactos:
        print(f"  - Id: {contacto["id"]} \n"
            f"  - Nombre: {contacto["nombre"]} \n"
            f"  - Apellido: {contacto["apellido"]} \n"
            f"  - Teléfono: {contacto["telefono"]}"
            )
        print("-"*31)             
    print("-="*20)
    print("")

def actualizar_contacto():
    print("\n----- Actualización de datos de contactos -----")
    funcion_lista_contactos()
    id = int(input(" --> Ingrese el valor del ID que desea modificar: "))
    for contacto in lista_contactos:
        if contacto["id"] == id:
            nombre = input("\n     -> Ingrese el nombre del contacto: ")        
            apellido = input("     -> Ingrese el apellido del contacto: ")
            telefono = input("     -> Ingrese el teléfono del contacto: ")
            contacto["nombre"] = nombre            
            contacto["apellido"] = apellido
            contacto["telefono"] = telefono
            print("\n   ---> Los datos se actualizaron con éxito. <--- ")
            print("-="*30)
            print("")
            break
    print("\n   ---> No se encontró el contacto.")

def eliminar_contacto():
    print("\n----- Eliminación de datos del contacto -----")
    funcion_lista_contactos()
    id = int(input(" --> Ingrese el valor del ID del contacto que desea Eliminar: "))
    for contacto in lista_contactos:
        if contacto["id"] == id:
            lista_contactos.remove(contacto)
            print("\n   ---> El contacto se eliminó con éxito. <--- ")
            print("-="*30)
            print("")
    print("\n   ---> No se encontró el contacto.")            

while True:
    print("\n**** Bienvenido al Sistema ****")    
    print("***** Agenda de Contactos *****\n")    
    print("------- Menú Principal --------")
    print("-"*31)
    print("  1. Lista de contactos")
    print("  2. Nuevo contacto")
    print("  3. Actualizar contacto")
    print("  4. Eliminar contacto")
    print("  5. Salir")
    print("")
    opcion = input(" --> Ingrese el número de la opción que desea: ")
    if opcion == "1" or opcion == "1." or opcion == "Lista":
        funcion_lista_contactos()
    elif opcion == "2" or opcion == "2." or opcion == "Nueva":
        nombre = input("\n     -> Ingrese el nombre del contacto: ")        
        apellido = input("     -> Ingrese el apellido del contacto: ")
        telefono = input("     -> Ingrese el telêfono del contacto: ")
        nuevo_contacto(nombre, apellido, telefono )
    elif opcion == "3" or opcion == "3." or opcion == "Actualizar":
        actualizar_contacto()
    elif opcion == "4" or opcion == "4." or opcion == "Eliminar":
        eliminar_contacto()          
    elif opcion == "5" or opcion == "5." or opcion == "Salir":
        break
        