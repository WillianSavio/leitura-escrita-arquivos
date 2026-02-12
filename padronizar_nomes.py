# 1. Abrir o arquivo nomes.txt

with open("nomes.txt", "r", encoding= "utf-8") as arquivo_nomes:
    
# Ler o documento
    nomes = arquivo_nomes.readlines()

with open ("nomes_padronizados.txt", "w", encoding= "utf-8") as arquivo_saida:
    # 3. percorrer o arquivo
    for nome in nomes:

# 4. Escrever a linha com nome convertido
        arquivo_saida.write(nome.upper())


        print("Arquivo criado com sucesso!")

        
