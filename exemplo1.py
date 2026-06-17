class Pessoa:
    def __init__(self, nomeDigitado, idadeDigitada, animalPreferido):
        self.nome = nomeDigitado
        self.idade = idadeDigitada
        self.animalPreferido = animalPreferido 

    def apresentar(self):
        print(f'Olá, meu nome é {self.nome} | Idade: {self.idade} | Animal: {self.animalPreferido}')

    def fazerAniversario(self):
        self.idade +=1
        print(f'{self.nome} fez Aniversario!')

    def verificarIdade(self):
        if self.idade <=18:
            print('Menor de idade!')
        else:
            print('Maior de idade!')

pessoa1 = Pessoa('João Pedro', 16, 'Urso')
pessoa1.apresentar()
pessoa1.fazerAniversario()
pessoa1.apresentar()
pessoa1.verificarIdade()

pessoa2 = Pessoa('Luiz', 39, 'Gato')
pessoa2.apresentar()
pessoa2.verificarIdade()

pessoa3 = Pessoa(input('Nome: '), int(input('Idade: ')), input('Animal: '))
pessoa3.apresentar()
pessoa3.verificarIdade()