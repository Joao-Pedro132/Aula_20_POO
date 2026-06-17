class Carro:
    def __init__(self, marca, modelo, velocidade):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = velocidade

    def acelerar(self):
        self.velocidade += 10
        print('O carro acelerou!')

    def freiar(self):
        self.velocidade = 0
        print('O carro parou!')
    
    def exibirvelocidade(self):
        if self.velocidade > 0:
            print(f'O carro da marca {self.marca} do modelo {self.modelo} está com a velocidade {self.velocidade}Km/H!')
        else:
            print(f'O carro da marca {self.marca} do modelo {self.modelo} Parou!')

carro1 = Carro('Fiat','Uno', 80 )
carro1.exibirvelocidade()
carro1.acelerar()
carro1.exibirvelocidade()
carro1.acelerar()
carro1.exibirvelocidade()
carro1.freiar()
carro1.exibirvelocidade()
