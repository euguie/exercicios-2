def q_69():
    primeiro = int(input('Primeiro termo:'))
    razao = int(input('Razão da Pa:'))
    
    soma = 0
    termo = primeiro
    
    for c in range (1,11):
        print (termo)
        soma = soma + termo
        termo = termo + razao
        
    print (f'As somas dos termos é: {soma}')