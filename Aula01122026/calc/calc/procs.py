

parcelas=[-1.243,2.79]


'''

def adicao(parcelas[0],parcelas[1]) -> float:
  return parcelas[0]+parcelas[1]
  
ta errado, pq a função adicao deve receber uma lista de parcelas e não dois parâmetros separados dela, pois a 
função sum() recebe uma lista de parcelas e retorna a soma de todas as parcelas, 
então a função adicao deve receber uma lista de parcelas e não dois parâmetros separados dela.  


'''


# função recebe uma lista de parcelas e retorna a soma de todas as parcelas

def adicao(parcelas: list) -> float:
  return sum(parcelas)  


print(adicao(parcelas))