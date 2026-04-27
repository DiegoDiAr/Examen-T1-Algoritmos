class Puesto:
    def __init__(self, codigo, descripcion, areaSolicitante, plazasRequeridas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo

lista = []

def mostrarUno(p):
    print("Codigo:", p.codigo)
    print("Descripcion:", p.descripcion)
    print("Area:", p.areaSolicitante)
    print("Plazas:", p.plazasRequeridas)
    print("Sueldo:", p.sueldo)
    print("-------------------------")

def AgregaPuesto():
    codigo = int(input("Codigo: "))
    descripcion = input("Descripcion: ")
    area = input("Area solicitante: ")
    plazas = int(input("Plazas requeridas: "))
    sueldo = float(input("Sueldo: "))

    if len(descripcion) < 3 or len(area) < 3:
        print("Texto minimo 3 letras")
        return

    if codigo <= 0 or plazas <= 0 or sueldo <= 0:
        print("Numeros deben ser mayores a cero")
        return

    for x in lista:
        if x.codigo == codigo or x.descripcion == descripcion or x.areaSolicitante == area:
            print("Dato repetido")
            return

    nuevo = Puesto(codigo, descripcion, area, plazas, sueldo)
    lista.append(nuevo)
    print("Puesto agregado")

def MostrarTodo():
    if len(lista) == 0:
        print("Lista vacia")
    else:
        for x in lista:
            mostrarUno(x)

def BorraPuesto():
    n = len(lista)

    for i in range(n-1):
        for j in range(n-1-i):
            if lista[j].codigo < lista[j+1].codigo:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux

    cod = int(input("Codigo a borrar: "))
    pos = -1

    for i in range(len(lista)):
        if lista[i].codigo == cod:
            pos = i

    if pos == -1:
        print("No existe")
    else:
        lista.pop(pos)
        print("Eliminado")

def BuscaSueldo():
    for i in range(1, len(lista)):
        aux = lista[i]
        j = i - 1

        while j >= 0 and lista[j].sueldo < aux.sueldo:
            lista[j+1] = lista[j]
            j = j - 1

        lista[j+1] = aux

    buscar = float(input("Ingrese sueldo: "))
    izq = 0
    der = len(lista)-1
    pos = -1

    while izq <= der:
        cen = (izq + der) // 2

        if lista[cen].sueldo == buscar:
            pos = cen
            break
        else:
            if buscar > lista[cen].sueldo:
                der = cen - 1
            else:
                izq = cen + 1

    if pos == -1:
        print("No encontrado")
    else:
        i = pos
        while i >= 0 and lista[i].sueldo == buscar:
            mostrarUno(lista[i])
            i = i - 1

        i = pos + 1
        while i < len(lista) and lista[i].sueldo == buscar:
            mostrarUno(lista[i])
            i = i + 1

def PuestosAContratar():
    monto = float(input("Monto total a invertir: "))
    n = len(lista)

    for i in range(n-1):
        mayor = i
        for j in range(i+1, n):
            total1 = lista[j].plazasRequeridas * lista[j].sueldo
            total2 = lista[mayor].plazasRequeridas * lista[mayor].sueldo
            if total1 > total2:
                mayor = j

        aux = lista[i]
        lista[i] = lista[mayor]
        lista[mayor] = aux

    suma = 0

    for x in lista:
        total = x.plazasRequeridas * x.sueldo
        if suma + total <= monto:
            mostrarUno(x)
            print("Total requerido:", total)
            suma = suma + total

    print("Total usado:", suma)

lista.append(Puesto(1,"Programador","TI",2,2500))
lista.append(Puesto(2,"Diseñador","Marketing",1,1800))
lista.append(Puesto(3,"Contador","Finanzas",1,2200))
lista.append(Puesto(4,"Analista","Sistemas",3,2100))
lista.append(Puesto(5,"Supervisor","Operaciones",2,2600))
lista.append(Puesto(6,"Soporte","Mesa",2,1700))

op = 0

while op != 6:
    print("1. Agrega Puesto")
    print("2. Mostrar Todo")
    print("3. Borra Puesto")
    print("4. Busca Sueldo")
    print("5. Puestos A Contratar")
    print("6. Salir")

    op = int(input("Ingrese opcion: "))

    if op == 1:
        AgregaPuesto()
    elif op == 2:
        MostrarTodo()
    elif op == 3:
        BorraPuesto()
    elif op == 4:
        BuscaSueldo()
    elif op == 5:
        PuestosAContratar()
    elif op == 6:
        print("Fin")
    else:
        print("Opcion incorrecta")