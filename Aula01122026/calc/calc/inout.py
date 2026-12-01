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



def writer():   
    pass

