from models import Produto

produto1= Produto('caderna',10,3, 'materiais da papelaria')
print(produto1.apresentar())

print(produto1.calcular_valor_estoque())

