import os

# Pega o diretório atual onde o script está rodando
pasta_atual = os.getcwd()

# Lista somente os arquivos (não pastas)
arquivos = [f for f in os.listdir(pasta_atual) if os.path.isfile(os.path.join(pasta_atual, f))]

# Mostra os arquivos encontrados
for arquivo in arquivos:
    print(arquivo)
