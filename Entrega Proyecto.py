def entradasistema():
    contrasena=1234
    intentos=3
    for i in range(intentos):
        contrasena1=int(input("Digite la contraseña para entrar al programa: "))
        if(contrasena1==contrasena):
            print("Correcto!")
            procesos()
        else:
            intentos=(intentos-1)
            print("Contraseña equivocada, te quedan", intentos, "intentos")
        if(intentos==0):
            print("Lo siento, la contraseña es incorrecta")
            exit()

def procesos():
##Datos para el mantenimiento de clientes##
    nombres=[]
    cedulas=[]
    direcciones=[]
    cierreclientes=0
##Datos para el mantenimiento de citas##
    encargados=[]
    productos=['Corte de cabello', 'Planchado de cabello', 'Manicure', 'Pedicure']
    precios=[5000, 10000, 12000, 12000]
    fechas=[]
    datoscitas=[]
    cierre=0
    total=0
##Inicio##
    opcion1=0
    opcion2=0
    opcion3=0
    opcion4=0
    while(opcion1==0):
        opcion1=0
        opcion2=0
        opcion3=0
        opcion4=0
        print("----------Bienvenido al sistema del salon de belleza----------")
        print("1. Clientes")
        print("2. Citas")
        print("3. Factura")
        print("4. Cierre")
        opcion1=int(input("Seleccione la opcion que desee: "))
        
##Clientes##
        if(opcion1==1):
            print("----------Mantenimiento de clientes----------")
            print("1. Incluir clientes")
            print("2. Modificar clientes")
            print("3. Eliminar clientes")
            opcion2=int(input("Digite que proceso desea hacer con el cliente: "))
            
##Incluir clientes##
        if(opcion2==1):
            cierreclientes=(cierreclientes+1)
            nombrecliente=str(input("Digite el nombre del cliente: "))
            nombres.append(nombrecliente)
            cedulacliente=int(input("Digite la cedula de dicho cliente: "))
            cedulas.append(cedulacliente)
            direccioncliente=str(input("Digite la direccion de dicho cliente: "))
            direcciones.append(direccioncliente)
            pregunta1=str(input("¿Desea agendar una cita?: "))
            if(pregunta1=="si"):
                opcion3=1
                datoscitas.append("N.C")
                encargados.append("N.C")
                fechas.append("N.C")
            else:
                opcion1=0
                datoscitas.append("N.C")
                encargados.append("N.C")
                fechas.append("N.C")


##Modificar clientes##
        if(opcion2==2):
            print("----------Proceso de modificacion de clientes----------")
            print(cedulas)
            x=int(input("Seleccione la cedula del cliente que desea modificar: "))
            x=(x-1)
            print("Va cambiar los datos del siguiente cliente: ")
            print(nombres[x])
            print(cedulas[x])
            print(direcciones[x])
            clientemodificar=str(input("Digite que desea cambiar del cliente: "))
            if(clientemodificar=="direccion"):
                direcciones.pop(x)
                direccioncliente=str(input("Digite la direccion del cliente: "))
                direcciones.insert(x, direccioncliente)
                print(nombres[x])
                print(cedulas[x])
                print(direcciones[x])
                opcion1=str(input("¿Desea ir al menu principal?: "))
                if(opcion1=="si"):
                    opcion1=0
                else:
                    opcion1=4
            else:
                nombrecliente=str(input("Digite el nombre del cliente: "))
                nombres.pop(x)
                nombres.insert(x, nombrecliente)
                print(nombres[x])
                print(cedulas[x])
                print(direcciones[x])
                confirmar=str(input("¿Desea ir al menu principal?: "))
                if(confirmar=="si"):
                    opcion1=0
                else:
                    opcion1=4
##Eliminar Clientes##
        if(opcion2==3):
            print("----------Proceso de eliminacion de clientes----------")
            print(nombres)
            print(cedulas)
            print(direcciones)
            print("Recuerde que son listas paralelas")
            eliminar=int(input("Digite que cliente desea eliminar: "))
            eliminar=(eliminar-1)
            print(nombres[eliminar])
            print(cedulas[eliminar])
            print(direcciones[eliminar])
            seguridad=str(input("¿Estas seguro que deseas eliminar al cliente?: "))
            if(seguridad=="si"):
                nombres.pop(eliminar)
                cedulas.pop(eliminar)
                direcciones.pop(eliminar)
                encargados.pop(eliminar)
                fechas.pop(eliminar)
                datoscitas.pop(eliminar)
                cierreclientes=(cierreclientes-1)
                print("------------Listas despues de eliminar al cliente------------")
                print(nombres)
                print(cedulas)
                print(direcciones)
                print("-------------------------------------------------------------")
            else:
                opcion1=0
            pregunta=str(input("¿Desea regresar al menu principal?: "))
            if(pregunta=="si"):
                opcion1=0
            else:
                opcion1=4
            
##Citas##
        if(opcion1==2):
            print("Mantenimiento de citas")
            print("1. Incluir cita")
            print("2. Modificar cita")
            print("3. Eliminar cita")
            opcion3=int(input("Digite que proceso desea hacer con las citas: "))
        
##Incluir citas##
        if(opcion3==1):
            print("----------Proceso de incluir citas----------")
            cierre=(cierre+1)
            print(nombres)
            print(cedulas)
            print(direcciones)
            print(encargados)
            print(datoscitas)
            print(fechas)
            entrada=int(input("Seleccione los datos del cliente al que le desea agregar la cita: "))
            entrada=(entrada-1)
            encargados.pop(entrada)
            fechas.pop(entrada)
            datoscitas.pop(entrada)
            nombreencargado=str(input("Digite el nombre del encargado: "))
            encargados.insert(entrada, nombreencargado)
            print("Los productos y sus precios son:")
            print("1. Corte de cabello", precios[0], "colones")
            print("2. Planchado de cabello", precios[1], "colones")
            print("3. Manicure", precios[2], "colones")
            print("4. Pedicure", precios[3], "colones")
            producto=int(input("Digite el numero del producto que va a aplicar: "))
            producto=(producto-1)
            datoscitas.insert(entrada, productos[producto])
            fecha=str(input("Digite la fecha de la cita: "))
            fechas.insert(entrada, fecha)             
            print("-------------Los datos de la cita-------------")
            print("Encargado: ",nombreencargado)
            print("Producto: ",productos[producto])
            print("Precio: ",precios[producto])
            print("Fecha: ",fecha)
            print("-------------Los datos del cliente-------------")
            print("Nombre: ",nombres[entrada])
            print("Cedula: ",cedulas[entrada])
            print("Direccion: ",direcciones[entrada])
            opcion1=int(input("Digite 3 para ver la factura: "))

        
##Modificar citas##
        if(opcion3==2):
            print("----------Proceso de modificacion de citas----------")
            print(nombres)
            print(cedulas)
            print(encargados)
            print(fechas)
            print(datoscitas)
            y=int(input("Seleccione la cita del cliente que desea modificar: "))
            y=(y-1)
            print("Va cambiar los datos de la siguiente cita: ")
            print(datoscitas[y])
            print(fechas[y])
            print("la cual corresponde al cliente cedula: ", cedulas[y])
            citamodificar=str(input("Digite que desea cambiar de la cita: "))
            if(citamodificar=="producto"):
                datoscitas.pop(y)
                print("1.",productos[0], precios[0], "colones")
                print("2.",productos[1], precios[1], "colones")
                print("3.",productos[2], precios[2], "colones")
                print("4.",productos[3], precios[3], "colones")
                print("Lista de productos despues de que se eliminaron los datos de la cita: ")
                print(datoscitas)
                producto=int(input("Digite el producto nuevo del cliente: "))
                producto=(producto-1)
                datoscitas.insert(y, productos[producto])
                total=(total-precios[y])
                print("Lista de productos despues de agregar el nuevo dato de la cita: ")
                print(datoscitas)
                print("El precio es: ", precios[producto])
                opcion1=int(input("Digite 3 para ver la nueva factura: "))
                
            else:
                fechas.pop(y)
                fechanueva=str(input("Digite la fecha de la nueva cita del cliente: "))
                fechas.insert(y, fechanueva)
                print("Cita despues de la modificacion: ")
                print(encargados[y])
                print(datoscitas[y])
                print(fechas[y])
                opcion1=int(input("Digite 3 para ver la nueva factura: "))
                
##Eliminar citas##
        if(opcion3==3):
            print("----------Proceso de eliminacion de citas----------")
            print(nombres)
            print(datoscitas)
            print(encargados)
            print(fechas)
            eliminar=int(input("Digite que cita desea eliminar: "))
            eliminar=(eliminar-1)
            print(datoscitas[eliminar])
            print(encargados[eliminar])
            print(fechas[eliminar])
            
            segu=str(input("¿Esta seguro que desea eliminar esta cita?: "))
            if(segu=="si"):
                encargados.pop(eliminar)
                fechas.pop(eliminar)
                datoscitas.pop(eliminar)
                cierre=(cierre-1)
                total=(total-totalpagar)
                print("----------Listas despues de eliminar la cita----------")
                print("Encargado(s) de las citas: ",encargados)
                print("Productos de las citas: ",datoscitas)
                print("Fechas de las citas: ",fechas)
                print("----------------------------------------------------------")
            else:
                opcion1=0
            conf=str(input("¿Desea regresar al menu principal?: "))
            if(conf=="si"):
                opcion1=0
            else:
                opcion1=4
##Factura##
        if(opcion1==3):
            modificar=str(input("¿Va a modificar la factura?: "))
            if(modificar=="no"):
                print("----------Espacio de factura-----------")
                IVA=(precios[producto]*(13/100))
                totalpagar=(precios[producto]+IVA)
                total=(total+totalpagar)
                print("Los datos de la factura son: ")
                print("Nombre del cliente: ",nombres[entrada])
                print("Cedula del cliente: ",cedulas[entrada])
                print("Direccion del cliente: ", direcciones[entrada])
                print("Encargado de la cita: ",encargados[entrada])
                print("Producto: ", productos[producto])
                print("Precio a pagar: ", totalpagar)
                print("Fecha de la cita: ", fechas[entrada])
                print("----------Espacio de factura----------")
                cont=str(input("¿Desea regresar al menu principal?: "))
                if(cont=="si"):
                    opcion1=0

                else:
                    opcion1=4
            
##Modificar factura##
            else:
                print("----------Espacio de factura----------")
                IVA=(precios[producto]*(13/100))
                totalpagar=(precios[producto]+IVA)
                total=(total+totalpagar)
                print("Los datos de la factura son: ")
                print("Nombre del cliente: ",nombres[y])
                print("Cedula del cliente: ",cedulas[y])
                print("Direccion del cliente: ", direcciones[y])
                print("Encargadoo de la cita: ",encargados[y])
                print("Producto: ", productos[producto])
                print("Precio a pagar: ", totalpagar)
                print("Fecha de la cita: ", fechas[y])
                print("------------Espacio de factura------------")
                salida=str(input("¿Desea regresar al menu principal?: "))
                if(salida=="si"):
                    opcion1=0
                else:
                    opcion1=4
            
##Cierre de caja##
        if(opcion1==4):
            print("----------Cierre de caja----------")
            print("Los datos de hoy son: ")
            print("El total de clientes registrados hoy: ", cierreclientes)
            print("El total de clientes con citas: ", cierre)
            print("Nombre de clientes: ", nombres)
            print("Cedula de clientes: ", cedulas)
            print("Direccion de clientes: ", direcciones)
            print("Cantidad de cortes de cabello de hoy: ", datoscitas.count("Cortes de cabello"))
            print("Cantidad de planchados de cabello de hoy: ", datoscitas.count("Planchado de cabello"))
            print("Cantidad de servicios de manos de hoy: ", datoscitas.count("Manicure"))
            print("Cantidad de servicios de pies de hoy: ", datoscitas.count("Pedicure"))
            print("El total de ingresos: ", total)
            print("===========================================================================")


#Programa Principal
entradasistema()
