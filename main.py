# Base de Conhecimento
livros = [
    {"Título": "Livro A", "Gênero": "Ficção Científica", "Faixa Etária": "Jovem"},
    {"Título": "Livro B", "Gênero": "Ficção Científica", "Faixa Etária": "Adulto"},
    # Adicione mais livros conforme necessário
]

# Regras de Recomendação
regras = [
    {"Condição": {"Gênero": "Ficção Científica", "Faixa Etária": "Jovem"}, "Recomendação": ["Livro A"]},
    {"Condição": {"Gênero": "Ficção Científica", "Faixa Etária": "Adulto"}, "Recomendação": ["Livro B"]},
    # Adicione mais regras conforme necessário
]

def recomendar_livros(preferencias):
    recomendacoes = []
    for regra in regras:
        condicao = regra["Condição"]
        if (preferencias["Gênero"] == condicao["Gênero"] and
                preferencias["Faixa Etária"] == condicao["Faixa Etária"]):
            recomendacoes.extend(regra["Recomendação"])
    return recomendacoes

def main():
    # Coletar preferências do usuário
    genero = input("Qual gênero de livro você prefere? ")
    faixa_etaria = input("Qual é a sua faixa etária? ")

    preferencias = {
        "Gênero": genero,
        "Faixa Etária": faixa_etaria
    }

    # Obter recomendações
    livros_recomendados = recomendar_livros(preferencias)

    # Mostrar recomendações
    if livros_recomendados:
        print("Livros Recomendados:")
        for livro in livros_recomendados:
            print(f"- {livro}")
    else:
        print("Nenhuma recomendação disponível para suas preferências.")

if __name__ == "__main__":
    main()
