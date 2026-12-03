#Projeto: Dicionário
#Autor: Rafael Souza de Pinho


escola ={

 #chave : valor
 "salas":"sala_12",
 "localizacao":"P19",
 "Qtd_lugares":"17", 
 "caracteristica":"ti"
    
  }
#Acessando dados de um dicionário
print(f'Sala disponível: {escola["salas"]}' )

#adicionando item no dicionário
escola["iluminacao"]="led"
print(f'Iluminação da sala: {escola["iluminacao"]}')