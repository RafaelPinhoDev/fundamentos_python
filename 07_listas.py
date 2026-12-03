#Projeto: Listas
#Autor: Rafael Souza de Pinho

#Lista de desejos
#           0           1       2       3
desejos = ['dinheiro', 'carro', 'ps5', 'viagem']
print(desejos)

# Adicionar um item na lista
desejos.append('mac')
print(desejos)

#alterar o conteudo de uma posição
#mudar o carro para uma bmw
desejos[1]= 'bmw'
print(desejos)


# deletar um item da lista
#excluir bmw

del desejos[1]
print(desejos)

#adicionando novo item na posição 1
desejos.insert(1,'dodge')
print(desejos)

#ordenando as listas
desejos.sort()
print(desejos)