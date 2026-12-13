#autora: Taís de jesus rodrigues
# projeto: dicionarios

escola = {
    # chave: valor
    "salas":"salas_12",
    "localização":"p19",
    "qtd-lugares":"17",
    "caracteristicas":"ti"
}
# acessando dados de um dicionario
print(f"sala disponível: {escola['salas']}")

# adicionando item no dicionario
escola["iluminação"]="led"
print(f"iluminação da sala{escola['iluminação']}")