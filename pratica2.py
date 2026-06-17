class ContaBancaria:
    def __init__(self, titular, saldo, dinheiro):
        self.titular = titular
        self.saldo  = saldo
        self.dinheiro = dinheiro
    
    def deposito(self):
        self.dinheiro = int(input('Depositar: '))
        self.saldo += self.dinheiro
    
    def sacar(self):
        self.dinheiro = int(input('Sacar: '))
        if self.dinheiro <= self.saldo:
            self.saldo-= self.dinheiro
        else:
            print('Saldo insuficiente!')
    
    def mostrar(self):
        print(f'Olá {self.titular} seu saldo é de {self.saldo}')

pessoa1 = ContaBancaria(input('Nome: '), 100, 0)
pessoa1.mostrar()
pessoa1.sacar()
pessoa1.mostrar()
pessoa1.deposito()
pessoa1.mostrar()

        