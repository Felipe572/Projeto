import random

# Personagem: Classe mae
# Heroi: Controlado pelo jogador
# Inimigo: Controlado pelo sistema

class Personagem:
    def __init__(self, nome, vida, nivel):
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel
    
    def get_nome(self):
        return self.__nome
    
    def get_vida(self):
        return self.__vida
    
    def get_nivel(self):
        return self.__nivel
    
    def exibir_detalhes(self):
        return f"Nome: {self.get_nome()}, \nVida: {self.get_vida()}, \nNível: {self.get_nivel()}"
    
    def receber_ataque(self, dano):
        self.__vida -= dano
        if self.__vida < 0:
            self.__vida = 0

    def atacar(self, alvo):
        dano = random.randint(self.get_nivel() * 2, self.get_nivel() * 4 )
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} ataca {alvo.get_nome()} causando {dano} de dano!")

    
class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade

    def get_habilidade(self):
        return self.__habilidade
    
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}, \nHabilidade: {self.get_habilidade()}"
    
    def flecha_explosiva(self, alvo):
        dano = random.randint(self.get_nivel() * 5, self.get_nivel() * 8 )
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} usou a Flecha Explosiva no {alvo.get_nome()} causando {dano} de dano!")

    def flecha_envenenada(self, alvo):
        dano = random.randint(self.get_nivel() * 3, self.get_nivel() * 6 )
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} usou a Flecha Envenenada no {alvo.get_nome()} causando {dano} de dano!")
    
class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}, \nTipo: {self.get_tipo()}"
    
class Jogo:
    """" Classe orquestradora do jogo """
    def __init__(self):
        self.heroi = Heroi(nome="Arqueiro Verde", vida=100, nivel=5, habilidade="Tiro com Arco")
        self.inimigo = Inimigo(nome="Goblin", vida=80, nivel=5, tipo="Monstro")

    def iniciar_jogo(self):
        """ Fazer a gestão da batalha entre herói e inimigo """
        print("Iniciando o jogo...\n")
        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() > 0:
            print("Detalhes do Herói:")
            print(self.heroi.exibir_detalhes())
            print("\nDetalhes do Inimigo:")
            print(self.inimigo.exibir_detalhes())
            print("\nBatalha em andamento...\n")
            
            # Simulação simples de batalha
            input("Pressione Enter para o Herói atacar...")
            escolha = input("Escolha o ataque (1 - Flecha normal, 2 - Flecha Explosiva, 3 - Flecha envenenada): ")

            if escolha == '1':
                self.heroi.atacar(self.inimigo)
            elif escolha == '2':
                self.heroi.flecha_explosiva(self.inimigo)
            elif escolha == '3':
                self.heroi.flecha_envenenada(self.inimigo)
            else:
                print("Ataque invalido, escolha uma opção válida.")

            if self.inimigo.get_vida() > 0:
                # Inimigo contra-ataca
                self.inimigo.atacar(self.heroi)

        if self.heroi.get_vida() > 0:
            print(f"\nParabéns! {self.heroi.get_nome()} venceu a batalha!")
        else:
            print(f"\n{self.inimigo.get_nome()} venceu a batalha! Tente novamente.")

# Criar instância do jogo e iniciar
jogo = Jogo()
jogo.iniciar_jogo()