class Produto:
    def __init__(self, nome, preco, estoque, categoria):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.categoria = categoria
    
    def apresentar(self):
        return f'Nome: {self.nome} | Preço: R${self.preco} | Estoque: {self.estoque} | Categoria: {self.categoria}'

    def calcular_valor_estoque(self):
        valor = self.preco * self.estoque
        return valor
    
    def atualizar_estoque(self):
        print('[1] Retirar do Estoque' \
        '      [2] Adicionar ao Estoque')

        escolha = int(input('Digite a Opção: '))

        if escolha == 1:
            qtd_adicionada =int(input('Quantidade que deseja Adicionar:'))
            self.estoque += qtd_adicionada
            return self.estoque
        elif escolha ==2:
            qtd_retirada = int(input('Quantidade que deseja retirar: '))
            if qtd_retirada > self.estoque:
                print("A Quantidade de Estoque nao é suficiente")
            return self.estoque
        else:
            print(f'Escolha uma opção correta')
