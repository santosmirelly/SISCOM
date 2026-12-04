class Conta:
    def __init__(self,nome_titular):
        self.nome_titular = nome_titular
        self.poupanca = 0

    def depositar(self,valor):
        self.poupanca += valor

    @property
    def poupanca(self):
        return self._poupanca
    
    @poupanca.setter
    def poupanca(self, valor):
        if valor < 0:
            raise ValueError ("Valor não pode ser negativo")
        self._poupanca = valor
    
conta1= Conta("Mirelly")
conta1.poupanca = -2

print(conta1.nome_titular)
print(conta1.poupanca)

       