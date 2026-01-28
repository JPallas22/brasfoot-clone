from futebol import Jogador, Time
import random

def adicionar_22_jogadores_padrao(time, nomes_base):
    """
    Adiciona 22 jogadores (11 titulares e 11 reservas) a um time,
    usando nomes e habilidades baseados no padrão inicial.
    
    Args:
        time (Time): O objeto Time ao qual os jogadores serão adicionados.
        nomes_base (list): Lista de 22 nomes fictícios para os jogadores.
    """
    
    habilidades_titulares = [
        (60, 95, "GOL"), (70, 90, "DEF"), (80, 85, "DEF"), (85, 80, "DEF"), (88, 75, "DEF"),
        (90, 70, "MEI"), (92, 65, "MEI"), (95, 60, "MEI"),
        (98, 55, "ATA"), (96, 58, "ATA"), (94, 62, "ATA")
    ]
    
    habilidades_reservas = [
        (55, 90, "GOL"), (65, 85, "DEF"), (75, 80, "DEF"), (80, 75, "DEF"), (82, 70, "DEF"),
        (85, 65, "MEI"), (88, 60, "MEI"), (90, 55, "MEI"),
        (92, 50, "ATA"), (90, 53, "ATA"), (88, 57, "ATA")
    ]

    random.shuffle(nomes_base)

    for i, (ataque, defesa, posicao) in enumerate(habilidades_titulares):
        nome = nomes_base.pop()
        time.adicionar_jogador(Jogador(nome, posicao, ataque, defesa, is_starter=True))

    for i, (ataque, defesa, posicao) in enumerate(habilidades_reservas):
        nome = nomes_base.pop()
        time.adicionar_jogador(Jogador(nome, posicao, ataque, defesa, is_starter=False))

def criar_times_e_jogadores():
    """Cria e inicializa todos os 20 times e seus 22 jogadores."""

    times = []
    dinheiro_base = 50000000

    nomes_times = [
        "Santos", "Palmeiras", "São Paulo", "Corinthians", 
        "Flamengo", "Vasco", "Fluminense", "Botafogo",
        "Atlético-MG", "Cruzeiro", "Internacional", "Grêmio",
        "Mirassol", "RedBull Bragantino", "Bahia", "Vitória",
        "Fortaleza", "Ceará", "Juventude", "Sport"
    ]

    nomes_ficticios = []
    nomes = ["Silva", "Junior", "Souza", "Lima", "Ferreira", "Oliveira", "Costa", "Almeida"]
    sobrenomes = ["Neto", "Filho", "Gomes", "Dias", "Melo", "Rocha", "Pires", "Carvalho", "Moraes", "Xavier"]
    
    for i in range(20):
        nomes_time = []
        for j in range(22):
            nome_completo = f"{random.choice(nomes)} {random.choice(sobrenomes)} {i+1}{j+1}"
            nomes_time.append(nome_completo)
        nomes_ficticios.append(nomes_time)

    for i, nome_time in enumerate(nomes_times):
        time = Time(nome_time, dinheiro_inicial=dinheiro_base)
        adicionar_22_jogadores_padrao(time, nomes_ficticios[i])
        times.append(time)

    return times

if __name__ == "__main__":
    times_criados = criar_times_e_jogadores()
    print(f"Total de times criados: {len(times_criados)}")
    
    for time in times_criados:
        titulares = [j for j in time.jogadores if j.is_starter]
        reservas = [j for j in time.jogadores if not j.is_starter]
        
        print(f"\n--- {time.nome} ---")
        print(f"Total de jogadores: {len(time.jogadores)}")
        print(f"Titulares: {len(titulares)}, Reservas: {len(reservas)}")
        print(f"Dinheiro: R$ {time.dinheiro}")

        goleiro = next((j for j in titulares if j.posicao == "GOL"), None)
        if goleiro:
            print(f"Goleiro Titular: {goleiro.nome} (Atq: {goleiro.habilidade_ataque}, Def: {goleiro.habilidade_defesa})")
        else:
            print("Goleiro Titular não encontrado.")
