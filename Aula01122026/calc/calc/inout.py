def reader():
  i= 0
  parcelas=[]
  while i<2:
        parcela = float(input("Digite a parcela: "))
        parcelas.append(parcela)
        i+=1    
  operacao = input("""Digite a operação:  
  '+' para adição, 
  '-' para subtração, 
  '*' para multiplicação,
  '/' para divisão: """)
  return parcelas, operacao   

print(reader())

## ta gerando erro, pois aceita qualquer valor digitado, e não apenas os valores esperados, que são '+', '-', '*' e '/'.
## usar o match ou if



def writer():   
    pass

