class Produto:
    def __init__(self, nome, preco, estoque, categoria, fornecedor):
        self.nome = nome
        self.preco = preco
        self.estoque = int(estoque)
        self.categoria = categoria
        self.fornecedor = fornecedor
    
    @property
    def preco (self):
        return self._preco
    
    @preco.setter
    def preco (self,valor):
        if valor < 0:
            raise ValueError ("O preço tem que ser positivo!")
        self.valor = float(self.preco)

    @property
    def estoque(self):
        return self._estoque
    
    @estoque.setter
    def estoque(self, quantidade):
        if quantidade < 0:
            raise ValueError ("Coloque uma quantidade válida!")
    
    def apresentar(self):
        return (
            f'Produto: {self.nome}\n'
            f'Preço: R$ {self.preco}\n'
            f'Estoque: {self.estoque}\n'
            f'Categoria: {self.categoria.nome}\n'
            f'Fornecedor: {self.fornecedor.nome}\n'
        )

    def calcular_valor_estoque(self):
        valor = self.estoque * self.preco
        return valor
    
    def adicionar_estoque(self, quantidade):
        if quantidade <= 0:
            raise ValueError ("A quantidade deve ser maior que zero")
        self.estoque += quantidade
        print(f'A quantidade {quantidade} foi adicionada ao estoque')
        print(f'Quantidade em estoque atual: {self.estoque}')

    def remover_estoque(self,quantidade):
        if quantidade <= 0:
            raise ValueError (" A quantidade deve ser maior que zero")
        if self.estoque <quantidade:
            raise ValueError (f"Estoque insuficiente. Quantidade atual {self.estoque}")
        self.estoque -= quantidade
        print(f'A quantidade {quantidade} foi removida do estoque.')
        print(f'Quantidade em estoque atual: {self.estoque}\n')

    def esta_com_estoque_baixo(self):
        if self.estoque <=5:
            return True
        return False
    
    class ProdutoComGarantia:
        def __init__(self,nome,preco,estoque,categoria,fornecedor,meses_garantia):
            self.nome = nome
            self.preco = float(preco)
            self.estoque = int(estoque)
            self.categoria = categoria
            self.fornecedor = fornecedor 
            self.meses_garantia = meses_garantia

        