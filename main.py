# Base de Conhecimento
armas = [
    {"Nome": "Militech M-10AF Lexington", "Tipo": "Pistola", "Alcance": "Curto", "Tecnologia": "Convencional"},
    {"Nome": "Arasaka HJSH-18 Masamune", "Tipo": "Rifle de Assalto", "Alcance": "Médio", "Tecnologia": "Convencional"},
    {"Nome": "Kang Tao G-58 Dian", "Tipo": "SMG", "Alcance": "Curto", "Tecnologia": "Smart"},
    {"Nome": "Tsunami Nekomata", "Tipo": "Rifle de Precisão", "Alcance": "Longo", "Tecnologia": "Tech"},
    {"Nome": "Katanas da Arasaka", "Tipo": "Corpo a Corpo", "Alcance": "Curto", "Tecnologia": "Lâmina"},
]

# Regras de Recomendação
regras = [
    {"Condição": {"Tipo": "Pistola", "Alcance": "Curto"}, "Recomendação": ["Militech M-10AF Lexington"]},
    {"Condição": {"Tipo": "Rifle de Assalto", "Alcance": "Médio"}, "Recomendação": ["Arasaka HJSH-18 Masamune"]},
    {"Condição": {"Tipo": "SMG", "Tecnologia": "Smart"}, "Recomendação": ["Kang Tao G-58 Dian"]},
    {"Condição": {"Tipo": "Rifle de Precisão", "Tecnologia": "Tech"}, "Recomendação": ["Tsunami Nekomata"]},
    {"Condição": {"Tipo": "Corpo a Corpo", "Tecnologia": "Lâmina"}, "Recomendação": ["Katanas da Arasaka"]},
]

def recomendar_armas(preferencias):
    recomendacoes = []
    for regra in regras:
        condicao = regra["Condição"]
        if all(preferencias.get(chave) == valor for chave, valor in condicao.items()):
            recomendacoes.extend(regra["Recomendação"])
    return recomendacoes

def main():
    # Coletar preferências do usuário
    tipo = input("Qual tipo de arma você prefere? (Pistola, Rifle de Assalto, SMG, Rifle de Precisão, Corpo a Corpo): ")
    alcance = input("Qual o alcance desejado? (Curto, Médio, Longo): ")
    tecnologia = input("Prefere alguma tecnologia? (Convencional, Smart, Tech, Lâmina): ")

    preferencias = {
        "Tipo": tipo,
        "Alcance": alcance,
        "Tecnologia": tecnologia
    }

    # Obter recomendações
    armas_recomendadas = recomendar_armas(preferencias)

    # Mostrar recomendações
    if armas_recomendadas:
        print("\nArmas Recomendadas:")
        for arma in armas_recomendadas:
            print(f"- {arma}")
    else:
        print("\nNenhuma recomendação disponível para suas preferências.")

if __name__ == "__main__":
    main()