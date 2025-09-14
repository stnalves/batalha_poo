import random
from time import sleep

# Personagem: classe mãe
# Heroi: controlado pelo usuário
# Inimigo: adversário do usuário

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
        return f'Nome: {self.get_nome()}\nVida: {self.get_vida()}\nNível: {self.get_nivel()}'
    
    def receber_ataque(self, dano):
        self.__vida -= dano
        if self.__vida < 0:
            self.__vida = 0

    def atacar(self, alvo):
        dano = random.randint(self.__nivel * 2, self.__nivel * 4)
        alvo.receber_ataque(dano)
        print(f'{self.get_nome()} atacou {alvo.get_nome()} e causou {dano} de dano!')

class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade

    def get_habilidade(self):
        return self.__habilidade
    
    def exibir_detalhes(self):
        return f'{super().exibir_detalhes()}\nHabilidade: {self.get_habilidade()}\n'
    
    def ataque_especial(self, alvo):
        dano = random.randint(self.get_nivel() * 5, self.get_nivel() * 8)
        alvo.receber_ataque(dano)
        print(f'{self.get_nome()} usou a habilidade especial {self.get_habilidade()} em {alvo.get_nome()} e causou {dano} de dano!')
    
class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir_detalhes(self):
        return f'{super().exibir_detalhes()}\nTipo: {self.get_tipo()}\n'
    
class Jogo:
    ''' Classe orquestradora do jogo '''

    def __init__(self):
        self.heroi = Heroi(nome='Herói', vida=100, nivel=5, habilidade='Super Força')
        self.inimigo = Inimigo(nome='Morcego', vida=50, nivel=5, tipo='Voador')

    def iniciar_batalha(self):
        ''' Fazer a gestão da batalha em turnos '''
        print(f'{" Iniciando a batalha! ":=^80}')
        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() > 0:
            print('\n- Detalhes dos Personagens:')
            print('\n• Herói •')
            print(self.heroi.exibir_detalhes())
            print('• Inimigo •')
            print(self.inimigo.exibir_detalhes())
            sleep(3)

            input('Pressione Enter para atacar...')
            print('\nOpções:')
            print('1 - Ataque Normal\n2 - Ataque Especial')
            escolha = input('Escolha: ')
            print()
            print('--'*40)

            if escolha == '1':
                self.heroi.atacar(self.inimigo)
            elif escolha == '2':
                self.heroi.ataque_especial(self.inimigo)
            else:
                print('Escolha errada. Tente novamente!')

            if self.inimigo.get_vida() > 0:
                # Inimigo ataca o herói
                self.inimigo.atacar(self.heroi)

            print('--'*40)
            sleep(3)
        
        if self.heroi.get_vida() > 0:
            print('\nParabéns, você venceu a batalha!')
        else:
            print('\nVocê foi derrotado!')


def main():
    jogo = Jogo()
    jogo.iniciar_batalha()

main()