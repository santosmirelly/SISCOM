def entrarEvento(nome,idade):
    if idade < 18:
        raise ValueError (f'{nome} tem {idade} anos e não pode entrar no envento')
    return f'Entrada liberada! {nome} entrou no evento'


try:
    num = int(input("Digite um número: "))
except ValueError:
    print("Por favor digite um número válido!")


try:
    mensagem = entrarEvento('Lucas', 20)
    print(mensagem)
except ValueError as erro:
    print(f'Acesso negado:{erro}')



    from models import Categoria, Produto, Fornecedor,Movimento_estoque

categoria1 = Categoria("Eletrônicos", "Produtos eletrônicos e gadgets")
categoria2= Categoria("Papelaria", "Materias Escolares")
categoria3= Categoria("Informática", "Acessórios e Equipamentos")

fornecedor1= Fornecedor("Fornecedor A", "(27) 3253-2222", "fornecedora@gmail.com")
fornecedor2= Fornecedor("Fornecedor B", "(27) 3764-2986", "fornecedorb@gmail.com")

produto1 = Produto("Notebook", 5000.00, 10, categoria1, fornecedor1)
produto2 = Produto("Caneta", 2.50, 100, categoria2, fornecedor1)
produto3 = Produto("Teclado", 150.00, 20, categoria3, fornecedor2)


print(produto1.apresentar())
print(produto2.apresentar())
print(produto3.apresentar())

try:
    movimento1= Movimento_estoque('pqp', 5 ,'26/11/2026', produto1)
    movimento1.executar()

    movimento2= Movimento_estoque('entrada', 5, '26/11/2026', produto1)
    movimento2.executar()

    movimento3= Movimento_estoque("saída", 5, "26/11/2026", produto1)
    movimento3.executar()
except ValueError as erro:
    print(f'Ocorreu um erro: {erro}')

