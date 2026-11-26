class Movimento_Estoque:
    def __init__(self, tipo, quantidade, data, produto):
        self.tipo = tipo
        self.quantidade = int(quantidade)
        self.data = data
        self.produto = produto

    def apresentar(self):
        return(
            f'Tipo: {self.tipo}\n'
            f'Quantidade: {self.quantidade}\n'
            f'Data: {self.data}\n'
            f'Produto: {self.produto.nome}'
        )
    
    def executar(self):
        if self.tipo == "Entrada":
            self.produto.adicionar_estoque(self.quantidade)

        elif self.tipo == "Saída":
            if self.produto.estoque < self.quantidade:
                raise ValueError(
                    f"Estoque insuficiente para {self.produto.nome}\n"
                    f"Disponível: {self.produto.estoque}\n"
                    f"Solicitado: {self.quantidade}\n"
                )
            self.produto.adicionar_estoque - self.quantidade

        
        

