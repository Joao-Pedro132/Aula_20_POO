class ProdutoLoja:
    def __init__(self, nomedigitado, precodigitado, estoquedigitado):
        self.nome = nomedigitado
        self.preco = precodigitado
        self.estoque = estoquedigitado

    def adicionar_estoque(self, estoquedigitado):
        self.estoque += estoquedigitado 

    def vender(self,quantidadevendida):
        if quantidadevendida > self.estoque:
            print(f'Quantidade em estoque não sificiente {self.estoque}')
        else:
            self.estoque -= quantidadevendida
            print(f'O valor vendido foi: {self.preco * quantidadevendida}')
