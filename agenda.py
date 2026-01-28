import random

def gerar_rodadas(times):
    """
    Gerar a agenda de jogos para um torneio de todos contra todos (Round Robin).
    Retorna uma lista de rodadas, onde cada rodada é uma lista de confrontos.
    """

    times_copia = list(times)
    num_times = len(times_copia)

    if num_times % 2 != 0:
        times_copia.append("BYE")
        num_times += 1

    num_rodadas = num_times - 1

    times_a = times_copia[:num_times//2]
    times_b = times_copia[num_times//2:]

    random.shuffle(times_a)
    random.shuffle(times_b)

    rodadas = []

    for i in range(num_rodadas):
        rodada_atual = []

        for j in range(num_times // 2):
            time_1 = times_a[j]
            time_2 = times_b[-(j+1)]

            if time_1 != "BYE" and time_2 != "BYE":
                rodada_atual.append((time_1, time_2))

        rodadas.append(rodada_atual)

        ultimo_b = times_b.pop(0)
        ultimo_a = times_a.pop(-1)
        
        times_b.append(ultimo_a)
        times_a.insert(1, ultimo_b)

    rodadas_returno = []
    for rodada in rodadas:
        rodada_returno = [(visitante, mandante) for mandante, visitante in rodada]
        rodadas_returno.append(rodada_returno)

    return rodadas + rodadas_returno