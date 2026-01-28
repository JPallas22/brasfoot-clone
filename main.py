from futebol import Jogador, Time
from agenda import gerar_rodadas
import random
import math
import time
import sys
import tkinter as tk
from tkinter import messagebox
from dados_iniciais import criar_times_e_jogadores

def simular_partida(time_a, time_b):
    """Simula uma partida de futebol entre dois objetos Time."""

    ft_a = time_a.calcular_forca_total()
    ft_b = time_b.calcular_forca_total()

    fator_gols_max = 3

    probabilidade_a = ft_a / (ft_a + ft_b)
    probabilidade_b = ft_b / (ft_a + ft_b)

    gols_a_base = probabilidade_a * fator_gols_max + random.randint(0, 1)
    gols_b_base = probabilidade_b * fator_gols_max + random.randint(0, 1)

    gols_a = max(0, math.floor(gols_a_base))
    gols_b = max(0, math.floor(gols_b_base))

    if gols_a > gols_b:
        time_a.vitorias += 1
        time_b.derrotas += 1
    elif gols_b > gols_a:
        time_b.vitorias += 1
        time_a.derrotas += 1
    else:
        time_a.empates += 1
        time_b.empates += 1

    time_a.gols_pro += gols_a
    time_a.gols_contra += gols_b
    time_b.gols_pro += gols_b
    time_b.gols_contra += gols_a

    return (time_a.nome, gols_a, gols_b, time_b.nome)

class BrasfootGUI:

    BG_PRINCIPAL = '#dbdddf'
    BG_DESTAQUE = '#225a29'
    BG_SECUNDARIO = '#667523'
    BG_FRAME = '#f8f8f8'
    FG_TEXTO_CLARO = '#f8f8f8'
    FG_TEXTO_ESCURO = '#225a29'
    FONTE = ("Tahoma", 10)
    FONTE_TITULO = ("Tahoma", 14, "bold")
    FONTE_CABECALHO = ("Tahoma", 9, "bold")

    def __init__(self, master, times):
        self.master = master
        master.title("Brasfoot Clone - Gerenciador")
        master.config(bg=self.BG_PRINCIPAL)

        master.protocol("WM_DELETE_WINDOW", self.on_closing_root)

        self.times = times
        self.meu_time = self.times[0]
        
        self.rodada_atual = 0
        self.agenda = gerar_rodadas(self.times)
        self.total_rodadas = len(self.agenda)

        self.main_frame = tk.Frame(master, padx=5, pady=5, bg=self.BG_PRINCIPAL)
        self.main_frame.pack(fill="both", expand=True)

        self.criar_painel_agenda()
        self.criar_painel_tabela()
        self.criar_painel_acoes()
        
        self.atualizar_tabela()

    def on_closing_root(self):
        """Método chamado ao tentar fechar a janela principal."""

        if messagebox.askokcancel("Sair", "Tem certeza que deseja sair do jogo?"):
            self.master.destroy()
            sys.exit()

    def simular_jogo_interativo(self, time_a, time_b):
        """Simula uma única partida e retorna a diferença de força."""

        ft_a = time_a.calcular_forca_total()
        ft_b = time_b.calcular_forca_total()

        probabilidade_a = ft_a / (ft_a + ft_b)

        return probabilidade_a

    def criar_painel_agenda(self):
        """Cria o rótulo da rodada atual e os confrontos com rolagem."""
        
        agenda_container = tk.Frame(self.main_frame, pady=5, bg=self.BG_PRINCIPAL)
        agenda_container.pack(fill="x")

        self.rodada_label = tk.Label(agenda_container, 
                                     text=f"Próxima Rodada: {self.rodada_atual + 1}", 
                                     font=self.FONTE_CABECALHO, 
                                     bg=self.BG_PRINCIPAL, fg=self.FG_TEXTO_ESCURO)
        self.rodada_label.pack(pady=(0, 5))

        self.agenda_canvas = tk.Canvas(agenda_container, bg=self.BG_FRAME, height=100, highlightthickness=0)
        self.agenda_canvas.pack(side="left", fill="x", expand=True, padx=5)
        
        scrollbar = tk.Scrollbar(agenda_container, orient="vertical", command=self.agenda_canvas.yview)
        scrollbar.pack(side="right", fill="y")
        
        self.agenda_canvas.config(yscrollcommand=scrollbar.set)

        self.agenda_frame = tk.Frame(self.agenda_canvas, bg=self.BG_FRAME)
        self.agenda_window = self.agenda_canvas.create_window((0, 0), window=self.agenda_frame, anchor="nw")

        def _on_canvas_configure_agenda(event):
            self.agenda_canvas.itemconfig(self.agenda_window, width=event.width)
            self.agenda_canvas.config(scrollregion=self.agenda_canvas.bbox("all"))

        self.agenda_canvas.bind('<Configure>', _on_canvas_configure_agenda)

    def criar_painel_tabela(self):
        """Cria o frame e a estrutura da tabela de classificação com rolagem."""

        tabela_container = tk.Frame(self.main_frame, bg=self.BG_FRAME)
        tabela_container.pack(pady=5, fill="both", expand=True) 

        self.tabela_canvas = tk.Canvas(tabela_container, bg=self.BG_FRAME, height=350, highlightthickness=0)
        self.tabela_canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(tabela_container, orient="vertical", command=self.tabela_canvas.yview)
        scrollbar.pack(side="right", fill="y")
        
        self.tabela_canvas.config(yscrollcommand=scrollbar.set)

        self.tabela_frame = tk.Frame(self.tabela_canvas, borderwidth=1, relief="solid", bg=self.BG_FRAME)

        self.tabela_window = self.tabela_canvas.create_window((0, 0), window=self.tabela_frame, anchor="nw")

        def _on_canvas_configure_tabela(event):
            self.tabela_canvas.itemconfig(self.tabela_window, width=event.width)
            self.tabela_canvas.config(scrollregion=self.tabela_canvas.bbox("all"))

        self.tabela_canvas.bind('<Configure>', _on_canvas_configure_tabela)

    def criar_painel_acoes(self):
        """Cria os botões de ação (Simular, Gerenciar, Mercado)."""
        
        self.acoes_frame = tk.Frame(self.main_frame, pady=5, bg=self.BG_PRINCIPAL)
        self.acoes_frame.pack(fill="x")

        self.simular_btn = tk.Button(self.acoes_frame, 
                                     text="Simular Rodada", 
                                     command=self.simular_e_atualizar,
                                     bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO, 
                                     font=self.FONTE, activebackground=self.BG_SECUNDARIO)
        self.simular_btn.pack(side="left", padx=3, expand=True)

        self.gerenciar_btn = tk.Button(self.acoes_frame, 
                                       text="Gerenciar Meu Time", 
                                       command=self.abrir_tela_gerenciamento,
                                       bg='#688275', fg=self.FG_TEXTO_CLARO, 
                                       font=self.FONTE, activebackground=self.BG_SECUNDARIO)
        self.gerenciar_btn.pack(side="right", padx=3, expand=True)

        self.mercado_btn = tk.Button(self.acoes_frame, 
                                     text="Mercado de Transferências", 
                                     command=self.abrir_tela_mercado,
                                     bg='#688275', fg=self.FG_TEXTO_CLARO, 
                                     font=self.FONTE, activebackground=self.BG_SECUNDARIO)
        self.mercado_btn.pack(side="right", padx=3, expand=True)

    def atualizar_agenda_gui(self):
        """Atualiza o rótulo da rodada e a lista de confrontos na GUI."""
        
        if self.rodada_atual >= self.total_rodadas:
            self.rodada_label.config(text="CAMPEONATO FINALIZADO!")
            self.confrontos_label.config(text="")
            self.simular_btn.config(state=tk.DISABLED)
            return

        self.rodada_label.config(text=f"Rodada: {self.rodada_atual + 1} de {self.total_rodadas}")
        
        confrontos_texto = ""
        for time_a, time_b in self.agenda[self.rodada_atual]:
            confrontos_texto += f"{time_a.nome} (C) vs {time_b.nome} (F)\n"
            
        self.confrontos_label.config(text=confrontos_texto)

        self.agenda_frame.update_idletasks()
        self.agenda_canvas.config(scrollregion=self.agenda_canvas.bbox("all"))

    def atualizar_tabela(self):
        """Limpa e recria a tabela de classificação na GUI."""

        for widget in self.tabela_frame.winfo_children():
            widget.destroy()

        self.times.sort(key=lambda t: (t.calcular_pontos(), t.gols_pro - t.gols_contra, t.gols_pro), reverse=True)

        headers = ["POS", "TIME", "PTS", "V", "E", "D", "GP", "GC", "SG"]
        widths = [5, 18, 5, 3, 3, 3, 4, 4, 4]
        
        for col, (header, width) in enumerate(zip(headers, widths)):
            tk.Label(self.tabela_frame, text=header, width=width, font=self.FONTE_CABECALHO, 
                     bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO).grid(row=0, column=col, padx=0, pady=0, sticky="w")

        for i, time in enumerate(self.times):
            row_num = i + 1
            
            data = [
                str(row_num),
                time.nome,
                str(time.calcular_pontos()),
                str(time.vitorias),
                str(time.empates),
                str(time.derrotas),
                str(time.gols_pro),
                str(time.gols_contra),
                str(time.gols_pro - time.gols_contra)
            ]
            
            for col, text in enumerate(data):
                bg_color = self.BG_SECUNDARIO if time == self.meu_time else self.BG_FRAME
                fg_color = self.FG_TEXTO_CLARO if time == self.meu_time else self.FG_TEXTO_ESCURO
                
                label = tk.Label(self.tabela_frame, text=text, width=widths[col], bg=bg_color, fg=fg_color, font=self.FONTE)
                label.grid(row=row_num, column=col, padx=1, pady=1, sticky="w")

        self.tabela_frame.update_idletasks()
        self.tabela_canvas.config(scrollregion=self.tabela_canvas.bbox("all"))

    def simular_rodada(self):
        """Executa todos os confrontos da rodada atual."""
        rodada = self.agenda[self.rodada_atual]
        
        for time_a, time_b in rodada:
            simular_partida(time_a, time_b)

    def simular_e_atualizar(self):
        """Abre a tela interativa da rodada e inicia o cronômetro."""
        
        if self.rodada_atual >= self.total_rodadas:
            return

        is_valid, mensagem = self.meu_time.validar_escalacao()
        if not is_valid:
            tk.messagebox.showerror("Escalação Inválida", 
                                    f"A rodada não pode ser simulada. Corrija a escalação do seu time ({self.meu_time.nome}):\n\n{mensagem}")
            return
            
        self.abrir_tela_simulacao_interativa()

    def abrir_tela_simulacao_interativa(self):
        """Cria a janela com o cronômetro e inicia a simulação da rodada."""

        self.janela_simulacao = tk.Toplevel(self.master)
        self.janela_simulacao.title(f"Rodada {self.rodada_atual + 1} - Ao Vivo")
        self.janela_simulacao.geometry("800x600")
        self.janela_simulacao.config(bg=self.BG_PRINCIPAL)

        self.minuto_atual = 0
        self.placar_rodada = {}
        self.labels_placar = {}

        tk.Label(self.janela_simulacao, text=f"Rodada {self.rodada_atual + 1} - AO VIVO",
                 font=self.FONTE_TITULO, bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO, padx=10, pady=5).pack(pady=10, fill="x")
        
        self.cronometro_label = tk.Label(self.janela_simulacao, text="0 min", 
                                         font=("Tahoma", 20, "bold"), bg=self.BG_PRINCIPAL, fg=self.BG_DESTAQUE)
        self.cronometro_label.pack(pady=10)

        self.resultados_frame = tk.Frame(self.janela_simulacao, bg=self.BG_FRAME, padx=10, pady=10)
        self.resultados_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.preparar_jogos_da_rodada()

        self.iniciar_cronometro()

    def preparar_jogos_da_rodada(self):
        """Inicializa os placares e a estrutura visual de cada jogo da rodada."""
        
        rodada = self.agenda[self.rodada_atual]
        
        for i, (time_a, time_b) in enumerate(rodada):

            prob_a = self.simular_jogo_interativo(time_a, time_b)

            self.placar_rodada[(time_a.nome, time_b.nome)] = [0, 0, prob_a, time_a, time_b]

            confronto_frame = tk.Frame(self.resultados_frame, bg=self.BG_FRAME)
            confronto_frame.pack(fill="x", pady=2, padx=5)

            tk.Label(confronto_frame, text=time_a.nome, anchor="w", width=20, 
                     font=self.FONTE, bg=self.BG_FRAME, fg=self.FG_TEXTO_ESCURO).pack(side="left")

            placar_label = tk.Label(confronto_frame, text="0 x 0", width=8, 
                                    font=self.FONTE_TITULO, bg=self.BG_FRAME, fg=self.BG_DESTAQUE)
            placar_label.pack(side="left", expand=True)
            self.labels_placar[(time_a.nome, time_b.nome)] = placar_label

            tk.Label(confronto_frame, text=time_b.nome, anchor="e", width=20, 
                     font=self.FONTE, bg=self.BG_FRAME, fg=self.FG_TEXTO_ESCURO).pack(side="right")

    def iniciar_cronometro(self):
        """Avança o cronômetro e o minuto do jogo (1 minuto real = 1 minuto jogo)."""
        
        if self.minuto_atual < 45 or (self.minuto_atual >= 45 and self.minuto_atual < 90):
            
            self.minuto_atual += 1
            
            if self.minuto_atual <= 45:
                tempo_display = f"{self.minuto_atual} min"
                
            elif self.minuto_atual == 46:
                tempo_display = "46 min"
                
            else:
                tempo_display = f"{self.minuto_atual} min"

            self.cronometro_label.config(text=tempo_display)
            self.atualizar_simulacao(self.minuto_atual) 

            if self.minuto_atual == 45:
                self.abrir_tela_substituicao()

            else:
                self.janela_simulacao.after(300, self.iniciar_cronometro)

        elif self.minuto_atual >= 90:
            self.finalizar_rodada()

    def atualizar_simulacao(self, minuto):
        """Verifica se há gols em cada jogo no minuto atual."""

        chance_gol_base = 0.05

        for nomes, dados in self.placar_rodada.items():
            gols_a, gols_b, prob_a, time_a, time_b = dados
            
            prob_b = 1.0 - prob_a

            if random.random() < (prob_a * chance_gol_base):
                gols_a += 1
                
            if random.random() < (prob_b * chance_gol_base):
                gols_b += 1

            self.placar_rodada[nomes][0] = gols_a
            self.placar_rodada[nomes][1] = gols_b
            
            self.labels_placar[nomes].config(text=f"{gols_a} x {gols_b}")

    def abrir_tela_substituicao(self):
        """Abre a tela de substituição para o intervalo (Minuto 45)."""

        self.sub_out_player = None
        self.sub_in_player = None
        
        if hasattr(self, 'janela_simulacao'):
            self.janela_simulacao.withdraw() 
        
        janela_sub = tk.Toplevel(self.master)
        janela_sub.title("SUBSTITUIÇÕES - INTERVALO")
        janela_sub.geometry("800x600")
        janela_sub.config(bg=self.BG_PRINCIPAL)
        
        tk.Label(janela_sub, text=f"INTERVALO! Faça substituições no {self.meu_time.nome}", 
                 font=("Tahoma", 16, "bold"), bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO, pady=5).pack(pady=10, fill="x")

        main_sub_frame = tk.Frame(janela_sub, bg=self.BG_PRINCIPAL)
        main_sub_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.saida_var = tk.StringVar(janela_sub, "SAIR_NONE")
        self.entrada_var = tk.StringVar(janela_sub, "ENTRAR_NONE")

        titulares_frame = tk.Frame(main_sub_frame, bg=self.BG_FRAME, padx=10, pady=10)
        titulares_frame.pack(side="left", fill="both", expand=True, padx=10)
        
        tk.Label(titulares_frame, text="TITULARES (SELECIONE QUEM SAI)", font=self.FONTE_CABECALHO, 
                 bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO).pack(fill="x", pady=5)

        canvas_out = tk.Canvas(titulares_frame, bg=self.BG_FRAME)
        canvas_out.pack(side="left", fill="both", expand=True)
        scrollbar_out = tk.Scrollbar(titulares_frame, orient="vertical", command=canvas_out.yview)
        scrollbar_out.pack(side="right", fill="y")
        canvas_out.config(yscrollcommand=scrollbar_out.set)
        
        inner_frame_out = tk.Frame(canvas_out, bg=self.BG_FRAME)
        window_out = canvas_out.create_window((0, 0), window=inner_frame_out, anchor="nw", width=1)

        def _on_canvas_configure_out(event):
            canvas_out.itemconfig(window_out, width=event.width)
            canvas_out.configure(scrollregion=canvas_out.bbox("all"))

        canvas_out.bind('<Configure>', _on_canvas_configure_out)
        inner_frame_out.bind("<Configure>", lambda e: canvas_out.configure(scrollregion=canvas_out.bbox("all")))
        
        for jogador in self.meu_time.get_escalacao_inicial():
            rb = tk.Radiobutton(inner_frame_out, 
                                text=f"{jogador.nome} ({jogador.posicao}) - Força: {jogador.forca_ofensiva():.1f}", 
                                variable=self.saida_var, 
                                value=jogador.nome,
                                command=lambda j=jogador: self.selecionar_jogador_sub(j, 'SAIR'),
                                font=self.FONTE, bg=self.BG_FRAME, fg=self.FG_TEXTO_ESCURO, anchor="w")
            rb.pack(fill="x")

        reservas_frame = tk.Frame(main_sub_frame, bg=self.BG_FRAME, padx=10, pady=10)
        reservas_frame.pack(side="right", fill="both", expand=True, padx=10)

        tk.Label(reservas_frame, text="RESERVAS (SELECIONE QUEM ENTRA)", font=self.FONTE_CABECALHO, 
                 bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO).pack(fill="x", pady=5)

        canvas_in = tk.Canvas(reservas_frame, bg=self.BG_FRAME)
        canvas_in.pack(side="left", fill="both", expand=True)
        scrollbar_in = tk.Scrollbar(reservas_frame, orient="vertical", command=canvas_in.yview)
        scrollbar_in.pack(side="right", fill="y")
        canvas_in.config(yscrollcommand=scrollbar_in.set)
        
        inner_frame_in = tk.Frame(canvas_in, bg=self.BG_FRAME)
        window_in = canvas_in.create_window((0, 0), window=inner_frame_in, anchor="nw", width=1)
        def _on_canvas_configure_in(event):
            canvas_in.itemconfig(window_in, width=event.width)
            canvas_in.configure(scrollregion=canvas_in.bbox("all"))

        canvas_in.bind('<Configure>', _on_canvas_configure_in)
        inner_frame_in.bind("<Configure>", lambda e: canvas_in.configure(scrollregion=canvas_in.bbox("all")))

        titulares_nomes = {j.nome for j in self.meu_time.get_escalacao_inicial()}
        reservas = [j for j in self.meu_time.jogadores if j.nome not in titulares_nomes]

        if not reservas:
            tk.Label(inner_frame_in, 
                     text="A LISTA DE RESERVAS ESTÁ VAZIA!\nO filtro de dados não retornou reservas.", 
                     font=self.FONTE_CABECALHO, 
                     bg=self.BG_FRAME, 
                     fg="red", 
                     justify=tk.LEFT, 
                     wraplength=350).pack(pady=20, padx=10, fill="x")
        
        else:
            for jogador in reservas:
                rb = tk.Radiobutton(inner_frame_in, 
                                    text=f"{jogador.nome} ({jogador.posicao}) - Força: {jogador.forca_ofensiva():.1f}", 
                                    variable=self.entrada_var, 
                                    value=jogador.nome,
                                    command=lambda j=jogador: self.selecionar_jogador_sub(j, 'ENTRAR'),
                                    font=self.FONTE, bg=self.BG_FRAME, fg=self.FG_TEXTO_ESCURO, anchor="w")
                rb.pack(fill="x")

        self.status_sub_label = tk.Label(janela_sub, text="SAI: Ninguém | ENTRA: Ninguém", 
                                        font=("Tahoma", 12), bg=self.BG_PRINCIPAL, fg=self.BG_DESTAQUE)
        self.status_sub_label.pack(pady=10)

        tk.Button(janela_sub, text="EXECUTAR TROCA E CONTINUAR O JOGO", 
                  command=lambda: self.executar_substituicao(janela_sub),
                  bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO, font=self.FONTE_TITULO).pack(pady=10)

    def selecionar_jogador_sub(self, jogador, tipo):
        """Armazena o jogador selecionado para sair ou entrar."""
        if tipo == 'SAIR':
            self.sub_out_player = jogador
            print(f"Selecionado para SAIR: {jogador.nome}")
        elif tipo == 'ENTRAR':
            self.sub_in_player = jogador
            print(f"Selecionado para ENTRAR: {jogador.nome}")

        self.atualizar_status_substituicao()

    def executar_substituicao(self, janela_sub):
        """Valida a seleção e realiza a troca de status de titularidade."""

        
        if self.sub_out_player and self.sub_in_player:

            if self.sub_out_player.posicao == 'GOL' and self.sub_in_player.posicao != 'GOL':
                tk.messagebox.showerror("Erro de Posição", "A troca de um Goleiro deve ser por outro Goleiro.")
                return

            if self.sub_out_player.posicao != 'GOL' and self.sub_in_player.posicao == 'GOL':
                tk.messagebox.showerror("Erro de Posição", "Um jogador de linha não pode ser substituído por um Goleiro.")
                return

            self.sub_out_player.is_starter = False
            self.sub_in_player.is_starter = True
            
            tk.messagebox.showinfo("Sucesso!", f"Substituição realizada: Sai {self.sub_out_player.nome} ({self.sub_out_player.posicao}), Entra {self.sub_in_player.nome} ({self.sub_in_player.posicao}).")

            self.sub_out_player = None
            self.sub_in_player = None

            janela_sub.destroy()
            self.janela_simulacao.deiconify()
            self.iniciar_cronometro()
        else:
            tk.messagebox.showerror("Erro", "Selecione **um** jogador para sair e **um** para entrar.")

    def fechar_tela_substituicao(self, janela_sub):
        """Fecha a interface de substituição e retoma o foco para a simulação."""
        
        janela_sub.destroy()
    
    def atualizar_status_substituicao(self):
        """Atualiza o label de status para mostrar quem foi selecionado."""
        status_out = self.sub_out_player.nome if self.sub_out_player else "Ninguém"
        status_in = self.sub_in_player.nome if self.sub_in_player else "Ninguém"
        
        if hasattr(self, 'status_sub_label'):
            self.status_sub_label.config(text=f"SAI: {status_out} | ENTRA: {status_in}", fg=self.BG_DESTAQUE)

    def finalizar_rodada(self):
        """Processa os resultados finais e atualiza as tabelas."""
        
        self.janela_simulacao.destroy()

        self.abrir_tela_resultados_finais()

        self.rodada_atual += 1
        self.atualizar_tabela()
        self.atualizar_agenda_gui()      

    def abrir_tela_resultados(self, resultados_finais):
        """Cria uma janela simples para mostrar os resultados da rodada."""
        janela_resultados = tk.Toplevel(self.master)
        janela_resultados.title("Resultados da Rodada")
        janela_resultados.config(bg=self.BG_PRINCIPAL, padx=10, pady=10)
        
        tk.Label(janela_resultados, text="Resultados da Rodada", 
                 font=self.FONTE_TITULO, bg=self.BG_PRINCIPAL, fg=self.FG_TEXTO_ESCURO).pack(pady=10)

        for time_a, gols_a, gols_b, time_b in resultados_finais:
            texto = f"{time_a} {gols_a} x {gols_b} {time_b}"
            tk.Label(janela_resultados, text=texto, font=self.FONTE, bg=self.BG_PRINCIPAL, fg=self.FG_TEXTO_ESCURO).pack()

        tk.Button(janela_resultados, text="Continuar", 
                  command=janela_resultados.destroy,
                  bg=self.BG_DESTAQUE, fg=self.FG_TEXTO_CLARO).pack(pady=20)
    
    def abrir_tela_resultados_finais(self):

        resultados_finais = []
        for (nome_a, nome_b), dados in self.placar_rodada.items():
            gols_a, gols_b, _, time_a, time_b = dados
            
            if gols_a > gols_b:
                time_a.vitorias += 1
                time_b.derrotas += 1
            elif gols_b > gols_a:
                time_b.vitorias += 1
                time_a.derrotas += 1
            else:
                time_a.empates += 1
                time_b.empates += 1

            time_a.gols_pro += gols_a
            time_a.gols_contra += gols_b
            time_b.gols_pro += gols_b
            time_b.gols_contra += gols_a
            
            resultados_finais.append((nome_a, gols_a, gols_b, nome_b))

        self.placar_rodada = {}
        self.labels_placar = {}

        self.abrir_tela_resultados(resultados_finais)

    def abrir_tela_gerenciamento(self):
        """Abre a janela de gerenciamento de elenco e tática."""
        
        if hasattr(self, 'janela_elenco') and self.janela_elenco.winfo_exists():
            self.janela_elenco.destroy()

        self.janela_elenco = tk.Toplevel(self.master)
        self.janela_elenco.title("Gerenciar Elenco")
        self.janela_elenco.config(bg=self.BG_PRINCIPAL)
        
        elenco_frame = tk.Frame(self.janela_elenco, padx=10, pady=10, bg=self.BG_PRINCIPAL)
        elenco_frame.pack(fill="both", expand=True)

        self.forca_label = tk.Label(elenco_frame, 
                                    text=f"Elenco do {self.meu_time.nome} | Saldo: R$ {self.meu_time.dinheiro:,.2f}", 
                                    font=self.FONTE_TITULO, bg=self.BG_PRINCIPAL, fg=self.BG_DESTAQUE)
        self.forca_label.pack(pady=5)

        self.validacao_label = tk.Label(elenco_frame, text="", font=("Arial", 10))
        self.validacao_label.pack(pady=5)
        
        self.criar_tabela_elenco(elenco_frame, self.meu_time)
        
        self.atualizar_validacao_escalacao()

    def criar_tabela_elenco(self, parent_frame, clube):
        """Cria a tabela de jogadores para a tela de gerenciamento, incluindo opções de Venda/Titular."""
        
        tabela_elenco = tk.Frame(parent_frame, borderwidth=1, relief="solid")
        tabela_elenco.pack(pady=10)

        headers = ["Nome", "Posição", "Ataque", "Defesa", "Preparo", "Titular", "Valor Venda", "Ação"]
        widths = [18, 10, 8, 8, 8, 8, 12, 10]
        
        for col, (header, width) in enumerate(zip(headers, widths)):
            tk.Label(tabela_elenco, text=header, width=width, font=("Arial", 9, "bold")).grid(row=0, column=col, padx=2, pady=2)

        for i, jogador in enumerate(clube.jogadores):
            row = i + 1
            valor_venda = jogador.calcular_valor_mercado() 

            data = [
                jogador.nome,
                jogador.posicao,
                str(jogador.ataque),
                str(jogador.defesa),
                f"{jogador.preparo}%",
            ]

            for col, text in enumerate(data):
                anchor = "center" if col > 0 else "w"
                label = tk.Label(tabela_elenco, text=text, width=widths[col], anchor=anchor)
                label.grid(row=row, column=col, padx=2, pady=2)

            valor_text = f"R$ {valor_venda:,.2f}"
            label_valor = tk.Label(tabela_elenco, text=valor_text, width=widths[6], anchor="center")
            label_valor.grid(row=row, column=6, padx=2, pady=2)

            status_text = "✅" if jogador.is_starter else "❌"
            status_color = "green" if jogador.is_starter else "red"
            
            btn_titular = tk.Button(tabela_elenco, text=status_text, fg=status_color,
                                    width=widths[5], command=lambda j=jogador: self.toggle_titular(j))
            btn_titular.grid(row=row, column=5, padx=2, pady=2) 

            btn_vender = tk.Button(tabela_elenco, text="Vender", fg="red",
                                   width=widths[7], 
                                   command=lambda j=jogador, v=valor_venda: self.vender_jogador_gui(j, v))
            btn_vender.grid(row=row, column=7, padx=2, pady=2) 

    def toggle_titular(self, jogador):
        """Alterna o status de titular de um jogador e atualiza as GUIs."""

        jogador.is_starter = not jogador.is_starter

        if hasattr(self, 'validacao_label'):
            self.atualizar_validacao_escalacao() 

        self.atualizar_tabela()
        self.janela_elenco.destroy()
        self.abrir_tela_gerenciamento()

    def vender_jogador_gui(self, jogador, valor):
        """Executa a venda do jogador do seu elenco e atualiza o estado."""
        
        venda_sucesso = self.meu_time.vender_jogador(jogador, valor)
        
        if venda_sucesso:
            tk.messagebox.showinfo("Venda Concluída", f"Você vendeu {jogador.nome} por R$ {valor:,.2f}!")

            if hasattr(self, 'forca_label'):
                self.forca_label.config(text=f"Elenco do {self.meu_time.nome} | Saldo: R$ {self.meu_time.dinheiro:,.2f}")
            self.atualizar_tabela()
            self.janela_elenco.destroy()
            self.abrir_tela_gerenciamento()
            
        else:
            tk.messagebox.showerror("Erro de Venda", "O jogador não está no seu elenco. (Erro inesperado)")

    def atualizar_validacao_escalacao(self):
        """Verifica a escalação e atualiza a label de validação na tela de gerenciamento."""
        
        if not hasattr(self, 'validacao_label') or not self.validacao_label.winfo_exists():
            return

        is_valid, mensagem = self.meu_time.validar_escalacao()
        
        if is_valid:
            texto = "ESCALAÇÃO VÁLIDA (1 GOL, 10 LINHA)"
            cor = "green"
        else:
            texto = f"ESCALAÇÃO INVÁLIDA:\n{mensagem}"
            cor = "red"
            
        self.validacao_label.config(text=texto, fg=cor)

    def abrir_tela_mercado(self):
        """Abre a janela de mercado de transferências."""
        
        if hasattr(self, 'janela_mercado') and self.janela_mercado.winfo_exists():
            self.janela_mercado.destroy()
        
        self.janela_mercado = tk.Toplevel(self.master)
        self.janela_mercado.title("Mercado de Transferências")
        self.janela_mercado.config(bg=self.BG_PRINCIPAL)
        
        mercado_frame = tk.Frame(self.janela_mercado, padx=10, pady=10, bg=self.BG_PRINCIPAL)
        mercado_frame.pack(fill="both", expand=True)
        
        tk.Label(mercado_frame, text="Jogadores Disponíveis no Mercado", font=self.FONTE_TITULO, 
                 bg=self.BG_PRINCIPAL, fg=self.BG_DESTAQUE).pack(pady=5)

        self.saldo_label = tk.Label(mercado_frame, text=f"Seu Saldo: R$ {self.meu_time.dinheiro:,.2f}", 
                                    fg=self.BG_DESTAQUE, bg=self.BG_PRINCIPAL, font=self.FONTE_TITULO)
        self.saldo_label.pack(pady=5)
        
        self.criar_tabela_mercado(mercado_frame)

    def criar_tabela_mercado(self, parent_frame):
        """Cria a tabela listando os jogadores que não estão no seu time."""
        
        tabela_mercado = tk.Frame(parent_frame, borderwidth=1, relief="solid")
        tabela_mercado.pack(pady=10)
        headers = ["Time", "Nome", "Posição", "Ataque", "Defesa", "Valor", "Ação"]
        widths = [15, 18, 10, 8, 8, 12, 10]
        
        for col, (header, width) in enumerate(zip(headers, widths)):
            tk.Label(tabela_mercado, text=header, width=width, font=("Arial", 9, "bold")).grid(row=0, column=col, padx=2, pady=2)

        row_num = 1
        
        for clube in self.times:
            if clube != self.meu_time:
                for jogador in clube.jogadores: 
                    valor = jogador.calcular_valor_mercado()
                    
                    data = [
                        clube.nome,
                        jogador.nome,
                        jogador.posicao,
                        str(jogador.ataque),
                        str(jogador.defesa),
                        f"R$ {valor:,.2f}"
                    ]
                    
                    for col, text in enumerate(data):
                        anchor = "center" if col > 0 and col != 1 else "w"
                        label = tk.Label(tabela_mercado, text=text, width=widths[col], anchor=anchor)
                        label.grid(row=row_num, column=col, padx=2, pady=2)
                        
                    btn = tk.Button(tabela_mercado, 
                                    text="Comprar", 
                                    width=widths[6],
                                    command=lambda j=jogador, c=clube, v=valor: self.comprar_jogador_gui(j, c, v))
                    btn.grid(row=row_num, column=6, padx=2, pady=2)

                    row_num += 1

    def comprar_jogador_gui(self, jogador, time_vendedor, valor):
        """Executa a compra do jogador e atualiza o estado."""
        
        compra_sucesso = self.meu_time.comprar_jogador(jogador, valor)
        
        if compra_sucesso:
            time_vendedor.vender_jogador(jogador, valor)
            tk.messagebox.showinfo("Sucesso!", f"Você contratou {jogador.nome} por R$ {valor:,.2f}") 
            self.saldo_label.config(text=f"Seu Saldo: R$ {self.meu_time.dinheiro:,.2f}", fg="green")
            self.atualizar_tabela()
            self.janela_mercado.destroy()
            self.abrir_tela_mercado()
            
        else:
            tk.messagebox.showerror("Erro!", f"Saldo insuficiente para comprar {jogador.nome}.")

if __name__ == '__main__':
    root = tk.Tk()
    
    root.geometry("1080x720")
    
    times_do_campeonato = criar_times_e_jogadores()
    app = BrasfootGUI(root, times_do_campeonato)
    root.mainloop()