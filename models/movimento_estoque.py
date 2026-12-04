class Movimento_estoque:
    def __init__(self, tipo, quantidade, data, produto):
        self.tipo = tipo
        self.quantidade = int(quantidade)
        self.data = data
        self.produto = produto

    @property
    def tipo(self):
        return self._tipo
    
    @tipo.setter
    def tipo(self,valor):
        valor = valor.strip().lower()
        if valor != "saída" or valor!= "entrada":
            self._tipo = valor
        raise ValueError ("O tipo é inválido, digite 'entrada' ou 'saída'!")

    def apresentar(self):
        return(
            f'Tipo: {self.tipo}\n'
            f'Quantidade: {self.quantidade}\n'
            f'Data: {self.data}\n'
            f'Produto: {self.produto.nome}\n'
        )
    
    def executar(self):
        if self.produto.adicionar_estoque <= 0:
                raise ValueError ("A quantidade do movimento deve ser maior que zero.")
        if self.tipo == "entrada":
            return self.produto.adicionar_estoque(self.quantidade)
        return self.produto.remover_estoque(self.quantidade)
    
    def resumo_linha(self):
        return(
            f'Data: {self.data} | Tipo: {self.tipo} | Produto: {self.produto} | Quantidade: {self.quantidade}'
        )



        
        

