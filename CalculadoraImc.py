class Pessoa:
    def __init__(self,nome,altura,peso,):
        self.nome = nome
        self.altura = altura
        self.peso = peso
        self.IMC = 0

    def saudacao(self):
        print(f'Olá, {self.nome}!')

    def calculo_imc(self):
        self.IMC = self.peso / self.altura ** 2
        print(f'Seu IMC é: {self.IMC:.2f}')
        return self.IMC

    def classificacao(self):
        if self.IMC < 18.5:
            print('Classificação: Abaixo do peso' )

        elif self.IMC >= 18.5 and self.IMC <  24.9:
            print('Classificação: Peso normal')

        elif self.IMC >= 25 and self.IMC < 29.9:
            print('Classificação: Sobrepeso')

        elif self.IMC >=30 and self.IMC < 34.9:
            print('Classificação: Obesidade grau 1')

        elif self.IMC >=35 and self.IMC < 39.9:
            print('Classificação: Obesidade grau 2')

        else:
            print('Obesidade grau 3')


def menu_inicial():
    while True:
        print('--'*10,'Menu Inicial','--'*10)
        print('1- Calcule seu IMC\n2-Sair')
        opcao = input('Escolha um opção:')
        print('--'*26)
        if opcao == '1':
            p = Pessoa('', 0,0)
            p.nome = input('Digite o seu nome:')
            p.peso = float(input('Agora preciso que digite o seu peso:'))
            p.altura = float(input('Digite a sua altura:'))
            p.saudacao ()
            print()
            p.calculo_imc ()
            print()
            p.classificacao ()

        elif opcao == "2":
            break

        else:
            print('Opção inválida... Tente Novamente')



menu_inicial()