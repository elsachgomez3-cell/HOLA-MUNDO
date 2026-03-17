#funciones - son bloques de codigo que realiza una tarea especifica y que son reutilizables 

#funcion sin parametros ni devolucion de valor
def saludar():
    print("hola, bienvenidos al curso de python")
    
    
    
#funcion con parametros 

def saludo(nombre):
    print("hola "+nombre+"  bienvenido a clases")    

#funcion que devuelve valores
def suma(a, b):
    return a + b


#establecer valores por defecto para los parametros de una funcion 
def bienvenida(nombre="estudiante"):
    print("bienvenido ",nombre)
#llamada a la funcion
bienvenida
bienvenida("susana")
resultado = suma(10,20)
print("la suma es:", resultado)

#funcion con argumentos variables 
def sumador(*args):
    return sum(args)

#llamada a la funcion 
print(sumador(1,2,3,4,5))
print(sumador(1,2,5))


#llamda a la funcion 
saludo("bruno dias")
saludo("ricardo tapia")
#llamda a la funcion 
saludar()
saludar()