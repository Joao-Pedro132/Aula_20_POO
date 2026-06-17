class Notas:
    def __init__(self, aluno, nota):
        self.aluno = aluno
        self.nota = nota

    def mostrar_nota(self):
        print(f'A nota do Aluno {self.aluno} é {self.nota}')

    def verificarAprovacao(self):
        if self.nota > 7:
            print(f'O aluno {self.aluno} está aprovado!')
        else:
            print(f'O aluno {self.aluno} está reprovado!')

pessoa1 = Notas('Murilo Delaneze de Oliveira' , 8)
pessoa1.mostrar_nota()
pessoa1.verificarAprovacao()