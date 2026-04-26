# PESQUISA DE ATENDIMENTO AO CLIENTE
excelente = 0
bom = 0
ruim = 0

# SERÃO ENTREVISTADOS 50 CANDIDATOS
for i in range(1, 51):
    print(f"\nEntrevistado {i}")
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))

    while True:     
        print("\nPESQUISA DE SATISFAÇÃO: \n")
        print("1 - EXCELENTE")
        print("2 - BOM")
        print("3 - RUIM")
                
        opiniao = int(input("Digite sua opinião (1, 2 ou 3): "))
        if opiniao == 1:
            excelente += 1 
            break     
        elif opiniao == 2:
            bom += 1    
            break   
        elif opiniao == 3:
            ruim += 1 
            break       
        else:
            print("Opção inválida! Tente novamente ")
            
print("\n--- RESULTADO DA PESQUISA DE SATISFAÇÃO ---")
print(f"\nQuantidade de respostas 'EXCELENTE': {excelente}")
print(f"\nQuantidade de respostas 'RUIM': {ruim}\n\n")