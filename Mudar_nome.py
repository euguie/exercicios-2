import os

def encapsular_em_funcoes():
    pasta_origem = r"C:\Users\guilherme62077336\Documents\exercicios"
    pasta_destino = r"C:\Users\guilherme62077336\Documents\Mudar_nome\aaa"
    
    os.makedirs(pasta_destino,exist_ok=True)
    for i in range(1, 101):
        nome_arquivo = f'{i}.py'
        caminho_origem = os.path.join(pasta_origem, nome_arquivo)
        caminho_destino = os.path.join(pasta_destino, nome_arquivo)
        
        if os.path.exists(caminho_origem):
            with open(caminho_origem, 'r', encoding = 'utf-8') as f_entrada:
                linhas = f_entrada.readlines()
            with open(caminho_destino, 'w', encoding = 'utf-8') as f_saida:
                f_saida.write(f'def q_{i}():\n')
                if linhas:
                    f_saida.write(f'	{texto}')
                f_saida.write(f'Ola Mundo')
        
encapsular_em_funcoes()