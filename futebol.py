class Jogador:
    """Representa um jogador de futebol com atributos e funções básicas."""

    def __init__(self, nome, posicao, ataque, defesa, preparo=100, is_starter=False):
        self.nome = nome
        self.posicao = posicao
        self.ataque = ataque
        self.defesa = defesa
        self.preparo = preparo
        self.is_starter = is_starter

    def forca_ofensiva(self):
        """Calcula a força ofensiva do jogador, baseada na posição e preparo."""
        foco_ataque = 1.0 if self.posicao in ["ATA", "MEI"] else 0.5

        forca = (self.ataque * foco_ataque + self.defesa * (1 - foco_ataque))

        return forca * (self.preparo / 100)
    
    def __str__(self):
        """Representação em texto do jogador."""
        return (f"{self.nome} ({self.posicao}) | Ataque: {self.ataque}, Defesa: {self.defesa}"
                f"Preparo: {self.preparo}%")
    
    def calcular_valor_mercado(self):
        """Calcula o valor do jogador com base na sua habilidade média."""

        habilidade_media = (self.ataque + self.defesa) / 2

        multiplicador = (habilidade_media / 100) ** 2

        valor_base = 500000
        valor_maximo = 50000000

        valor = valor_base + (valor_maximo * multiplicador)

        return round(valor, -3)
    
class Time:
    """Representa um clube de futebol."""

    def __init__(self, nome, dinheiro_inicial=1000000):
        self.nome = nome
        self.jogadores = []
        self.dinheiro = dinheiro_inicial
        self.vitorias = 0
        self.empates = 0
        self.derrotas = 0
        self.gols_pro = 0
        self.gols_contra = 0

    def get_escalacao_inicial(self):
        """Retorna a lista de 11 jogadores marcados como titulares."""
        return [j for j in self.jogadores if j.is_starter]
        
    def adicionar_jogador(self, jogador):
        """Adiciona um objeto Jogador ao elenco"""
        self.jogadores.append(jogador)

    def calcular_forca_total(self):
        """Calcula a força total do time, utilizando apenas os jogadores titulares."""
        
        elenco_titular = self.get_escalacao_inicial()

        if not elenco_titular:
            elenco_titular = self.jogadores

        forca_total = sum(jogador.forca_ofensiva() for jogador in elenco_titular)
        return forca_total
    
    def comprar_jogador(self, jogador, valor):
        """Compra um jogador, deduzindo o valor do dinheiro do time."""
        
        if self.dinheiro >= valor:
            self.dinheiro -= valor
            self.jogadores.append(jogador)
            jogador.is_starter = False

            return True
        else:
            return False
        
    def calcular_pontos(self):
        """Calcula o total de pontos do time (Vitória=3, Empate=1)."""
        return (self.vitorias * 3) + self.empates

    def validar_escalacao(self):
        """Verifica se a escalação tem exatamente 1 GOL e 10 outros jogadores."""
        
        titulares = self.get_escalacao_inicial()
        
        contagem_gol = sum(1 for j in titulares if j.posicao == 'GOL')
        contagem_linha = sum(1 for j in titulares if j.posicao != 'GOL')
        
        erros = []
        
        if len(titulares) != 11:
            erros.append(f"Total: Requer *11* jogadores, encontrado *{len(titulares)}*.")

        if contagem_gol != 1:
            erros.append(f"GOL: Requer *1* goleiro, encontrado *{contagem_gol}*.")
            
        if contagem_linha != 10:
            erros.append(f"Linha: Requer *10* jogadores de linha, encontrado *{contagem_linha}*.")

        if erros:
            return (False, "\n".join(erros))
        else:
            return (True, "Escalação Válida")

    def vender_jogador(self, jogador, valor):
        """Vende um jogador, adicionando o valor ao dinheiro do time."""

        if jogador in self.jogadores:
            self.dinheiro += valor
            self.jogadores.remove(jogador)
            jogador.is_starter = False

            return True
        else:
            return False











    def __str__(self):
        return (f"--- {self.nome} ---\n"
                f"Força Total: {self.calcular_forca_total():.2f}\n"
                f"Elenco: {len(self.jogadores)} jogadores\n"
                f"Dinheiro: R${self.dinheiro:,.2f}")
    