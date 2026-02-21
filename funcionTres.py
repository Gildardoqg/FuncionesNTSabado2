#crear una lista de numeros enteros y calcular su promedio para retornarlo

def calcular_promedio_notas(notas):
    #como recorrer una lista en PY

    #suma=0

    #for nota in notas:
        #suma+=nota
    #promedio=suma/len(notas)
    #return promedio

    promedio=sum(notas)/len(notas)
    return promedio 

notas=[1,1,2]
print(calcular_promedio_notas(notas))
        
