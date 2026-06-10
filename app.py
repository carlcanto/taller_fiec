#libreriras
import random


# Secuencias ANSI para colores y estilos    #solo valido para VISUAL



#funciones
def seleccionar_palabra (x):                  #funcion 1
    a=random.randint(0,len(x)-1)
    return a
def separar_palabra(x,y):           #funcion 2
    letras= list(x[y])       #list: devuelve una lista con la cadena separada
    return letras
def desordenar_palabra(x):          #funcion 3
    a=random.sample(x,len(x))   #metodo sample: genera una lista de elemntos sin repetirlos. argumentos(iterable(de donde se generan los elementos), cantidad de elemntos a generar)
    for i in range (len(x)):
        #x[i]=x[random.randint(0,len(x))]
        x[i]=a[i]
        #x[i]=x[a]
    return x
def mostrar_pista(palabra_original):
    # Mostrar la mitad de la palabra original como pista
    longitud = len(palabra_original)
    mitad = longitud // 2 #Calcular la mitad dividiendo la longitud para darnos un entero qeu se usa para agarrar primeros carac
    pista = palabra_original[:mitad]  # Tomamos los primeros caracteres
    return pista
def titulos(x,y):                     #funcion 4
    #print("\tADIVINA Y ORDENA LA PALABRA")
    print(f"PALABRA {y+1}: ")
    for i in range (len(x)):
        #x[i].isupper()
        print(x[i],end=" ")     #end=" ": para imprimir letras en una fila
def capturar_palabra ():            #funcion 5
    cap_palab= input("\nAdivina la palabra: ")
    #FALTA CORREGIR QUE ACEPTE MAYUSCULAS Y MINUSCULAS INDISTINTAMENTE
    result=cap_palab.upper()
    return result
def verificar_palabra (x,y,z):        #funcion 6    verificar si la palabra ingresada es correcta
    if x[y]==z:
        return 1
    else:
        return 0
def puntuacion (x,y):                     #funcion 7: otorgar la puntacion de acuerdo a los intentos
    puntos=0
    if x==y:
        puntos=3
    elif(x==y-1):
        puntos=2
    elif(x==y-2):
        puntos=1

    return puntos                   
def ordenar (x,y,z):                      #funcion 8: ordenar puntajes descendente
    n=len(x)
    for i in range (n-1):
        mayor=y[i]
        nom=x[i]
        acert=z[i]
        ind=i
        for j in range (i+1,n):
            if y[j]>mayor:
                mayor=y[j]
                nom=x[j]
                acert=z[j]
                ind=j
        aux1=x[i]
        aux2=y[i]
        aux3=z[i]
        x[i]=x[ind]
        y[i]=y[ind]
        z[i]=z[ind]
        x[ind]=aux1
        y[ind]=aux2
        z[ind]=aux3

        
#programa principal
palabras = ["POLLO", "TIGRE", "ELEFANTE", "JIRAFA", "PANDA", "GALLINA", "PESCADO", "SERPIENTE", 
            "COCODRILO", "LORO", "TORTUGA", "HORMIGA", "GATO", "PERRO", 
            "CABALLO", "ANIME", "MESSI", "GIANNINA", "BELLAKEO", "FIEC","PATO","GOKU","MILK","CIELO",
            "MONTAÑA", "BOSQUE", "SAXOFON", "ESTRELLA", "CIUDAD", "CAMINO", "FUEGO", "LAGO", "DESIERTO" ]
nombre_Jug=[]
Puntos_x_Jug=[]
P_Correctas_x_Jug=[]


num_jug=int(input("Ingresa el numero de jugadores: "))
k=0
while(k<num_jug):   #un ciclo para la cantidad de jugadores
    print("="*10)
    j=0
    pt=0
    print("Jugador ",k+1)
    nombre=input("Ingresa tu Nickname: ")
    nombre_Jug.append(nombre)   #guardando nombres de jugadores
    print("="*70)
    print("\tADIVINA Y ORDENA LA PALABRA")
    print("="*70)
    print(f"Jugador:",nombre)
    cantidad_d_palabras=2
    correctas=0

    while(j<cantidad_d_palabras): #ciclo para mostrar 5 palabras diferentes a un jugador
        q=seleccionar_palabra(palabras)
        palabra_original = palabras[q]
        #print("que devuelve Q",q)
        w=separar_palabra(palabras,q)
        #print(q)    #verificando que devuelve func. 1
        #print(w)    #verificando que devuelve func. 2
        e=desordenar_palabra(w)
        #print(e)    #verificando que devuelve func. 3
        #titulos
        titulos(e,j)
        #for i in range (3,0,-1):        
        intentos=random.randint(1,3)
        i=intentos
        sw=0
        while(i!=0 and sw!=1):      #debe ser ciclo while que se detenga al igresar la palbra correcta

            print(f"\nINTENTOS DISPONIBLES: {i}")
            r=capturar_palabra()
            t=verificar_palabra(palabras,q,r)
            
            if t==1:            #verificando q devuelve func 6
                print(f"¡Correcto!\n")
                #print(i)       #verificando valor de i
                #c=i
                pt=pt+puntuacion(i,intentos)
                sw=1
                correctas=correctas+1
            else:                #verificando q devuelve func 6
                if intentos==2 and i!=1:  #EvALUA la canti de intent y luego manda pista
                    p = mostrar_pista(palabras[q])
                    print(f"💡Aquí tienes una pista:{p} ")
                elif intentos==3 and i==2:  
                    p = mostrar_pista(palabras[q])
                    print(f"💡Aquí tienes una pista: {p}")
                print(f"Incorrecto\n")
            i=i-1
        if sw == 0:
            print(f"La palabra correcta era:{palabra_original}")
        del palabras[q]  #eliminar palabra en el indice q de la lista para que no se repita
        j=j+1
    print(f"RESULTADO DE LA PARTIDA: \n--Palabras acertadas {correctas} / {cantidad_d_palabras}\n--Tu puntaje es: {pt}")
    Puntos_x_Jug.append(pt)
    P_Correctas_x_Jug.append(correctas)
    print("\n")
    #time.sleep(3)#detener ejecucion del prog por x segundos
    #os.system("cls")    #limpiar la pantalla
    
    k=k+1

print("PARTIDA TERMINADA")

print("="*90)
print("RESULTADOS FINALES: ")
ordenar(nombre_Jug,Puntos_x_Jug,P_Correctas_x_Jug)      #invocando funcion 8
print(f"{"Jugadores":15}{"Puntajes Totales":<15}  {"Cantidades de palabras correctas":<10}")
for i in range (len(nombre_Jug)):
    print(f"{nombre_Jug[i]:<15}\t\t{Puntos_x_Jug[i]:<17}\t{P_Correctas_x_Jug[i]:<10}")
print("".center(70,"-"))

print(f"Felicidades {nombre_Jug[0]}, has sido el ganador con {Puntos_x_Jug[0]} puntos")
print("".center(70,"-"))
print("="*90)
#Al volver debes añadir los nombres de los jugadores y mostrar la palabra correcta a lo atinar ningun