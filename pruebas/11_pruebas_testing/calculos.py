numbers=[10,-2,3,15,6,-8,9]
def media_positivos():
    positivos=[n for n in numbers if n>=0]
    return sum(positivos)/len(positivos)

def mayor_par():
    pares=[n for n in numbers if n%2==0]
    return max(pares)