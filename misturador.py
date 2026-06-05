# Importante: Utilizar a versão 3.12.8 do Vs Code, com as seguintes extensões instaladas: numpy e matplotlib, virtude utilização de gráfico. 

import matplotlib.pyplot as plt  # Importa a biblioteca para geração de gráficos

# Define a função que desenha a tabela de resultados no terminal
def exibir_tabela(v_A, v_B, v_M, v_C, v_P, f_ace_P, f_agu_P, f_iso_P):
    # Cria o texto do cabeçalho com alinhamentos específicos (< esquerda, > direita)
    header = f"{'Corrente':<18} | {'Vazao (kg/h)':<12} | {'Ace %':<7} | {'Agua %':<7} | {'Iso %':<7}"
    print("-" * 68)  # Imprime uma linha separadora
    print(header)    # Imprime o cabeçalho
    print("-" * 68)  # Imprime outra linha separadora
    
    # Lista contendo os dados de cada corrente (Nome, Vazão Total, Fração Ace, Fração Água, Fração Iso)
    linhas = [
        ["A (Acetona Pura)", v_A, 1.0, 0.0, 0.0],
        ["B (Solucao B)", v_B, 0.2, 0.8, 0.0],
        ["M (Intermediaria)", v_M, 0.6, 0.4, 0.0],
        ["C (Isopropanol)", v_C, 0.0, 0.0, 1.0],
        ["P (Produto Final)", v_P, f_ace_P, f_agu_P, f_iso_P]
    ]
    
    # Percorre cada item da lista 'linhas'
    for l in linhas:
        nome, vazao, ace, agu, iso = l[0], l[1], l[2], l[3], l[4] # Desempacota os valores da sublista
        # Imprime os valores formatando números decimais e convertendo frações para porcentagem (*100)
        print(f"{nome:<18} | {vazao:>12.2f} | {ace*100:>7.1f} | {agu*100:>7.1f} | {iso*100:>7.1f}")
    print("-" * 68) # Imprime linha final da tabela

# Define a função que faz os cálculos matemáticos do Balanço de Massa
def calcular_balanco(vazao_c):
    v_A = 500.0  # Define a vazão da Corrente A conforme o enunciado
    v_B = 500.0  # Define a vazão da Corrente B (calculada para manter 60% de acetona na mistura)
    v_M = v_A + v_B # Calcula a vazão da Corrente Intermediária (Mistura de A e B)
    v_P = v_M + vazao_c # Calcula a vazão do Produto Final (Mistura de M e C)
    
    f_ace_p = (v_A + v_B * 0.2) / v_P # Calcula a fração final de Acetona no Produto
    f_agu_p = (v_B * 0.8) / v_P       # Calcula a fração final de Água no Produto
    f_iso_p = vazao_c / v_P           # Calcula a fração final de Isopropanol no Produto
    
    return v_A, v_B, v_M, vazao_c, v_P, f_ace_p, f_agu_p, f_iso_p # Retorna todos os resultados

# Define a função que gera o gráfico visual
def gerar_grafico(vazao_base_c, variacao_x):
    v_c_lista = [] # Lista vazia para armazenar valores do eixo X (vazão)
    passos = 20    # Define a quantidade de pontos no gráfico
    inicio = max(0, vazao_base_c - variacao_x) # Define o valor inicial do eixo X
    fim = vazao_base_c + variacao_x            # Define o valor final do eixo X
    passo_v = (fim - inicio) / passos          # Calcula o intervalo entre cada ponto

    # Loop para preencher a lista de vazões do eixo X
    for i in range(passos + 1):
        v_c_lista.append(inicio + (i * passo_v))

    c_ace, c_agu, c_iso = [], [], [] # Listas vazias para as concentrações (eixo Y)

    # Loop para calcular os resultados de cada ponto do gráfico
    for v in v_c_lista:
        res = calcular_balanco(v) # Chama a função de cálculo para a vazão atual
        c_ace.append(res[5] * 100) # Adiciona a % de Acetona à lista
        c_agu.append(res[6] * 100) # Adiciona a % de Água à lista
        c_iso.append(res[7] * 100) # Adiciona a % de Isopropanol à lista

    plt.figure(figsize=(10, 6)) # Define o tamanho da janela do gráfico
    plt.plot(v_c_lista, c_ace, label='Acetona (%)', marker='o') # Plota a linha da Acetona
    plt.plot(v_c_lista, c_agu, label='Agua (%)', marker='s')    # Plota a linha da Água
    plt.plot(v_c_lista, c_iso, label='Isopropanol (%)', marker='^', color='red', linewidth=2) # Plota Isopropanol
    plt.axvline(vazao_base_c, color='gray', linestyle='--', label='Ponto Operacional') # Desenha linha vertical no ponto atual
    plt.title('Estudo de Cenario: Composicao vs Vazao C') # Define o título do gráfico
    plt.xlabel('Vazao da Corrente C (kg/h)') # Define legenda do eixo X
    plt.ylabel('Concentracao (%)')            # Define legenda do eixo Y
    plt.legend() # Exibe a legenda das cores/linhas
    plt.grid(True, alpha=0.3) # Ativa a grade no fundo do gráfico
    plt.show() # Exibe o gráfico na tela

# Início da execução do programa
print("\n=== 1. RESULTADOS DO EXERCICIO (PADRAO) ===")
res_padrao = calcular_balanco(176.47) # Calcula os valores para a meta de 15% de Iso
exibir_tabela(*res_padrao) # Exibe a tabela inicial descompactando os resultados

# Pergunta se o usuário quer ver o gráfico inicial
if input("Deseja gerar o grafico para estes dados? (s/n): ").lower() == 's':
    gerar_grafico(176.47, 50.0)

dres = [] # Lista para armazenar os números de DRE
while True: # Loop para entrada de múltiplos DREs
    entrada = input("\nInsira o DRE (inteiro, ate 3 casas): ") # Recebe o número
    if entrada.isdigit() and len(entrada) <= 3: # Valida se é número e tem até 3 dígitos
        dres.append(int(entrada)) # Adiciona à lista convertendo para inteiro
    else:
        print("Erro: Entrada invalida.") # Mensagem de erro para entrada ruim
        continue
    if input("Deseja inserir outro DRE para a media? (s/n): ").lower() != 's': # Pergunta se continua
        break

media_dre = sum(dres) / len(dres) # Calcula a média aritmética dos DREs inseridos
print(f"\n>> MEDIA DOS DREs CALCULADA (X): {media_dre:.2f}") # Exibe a média

vazao_final_c = 176.47 # Define a vazão C inicial como a padrão
# Pergunta se o usuário quer mudar a vazão de Isopropanol
if input("\nDeseja alterar a vazao da Corrente C? (s/n): ").lower() == 's':
    # Pergunta se quer usar o valor da média calculada
    if input(f"Usar a media do DRE ({media_dre:.2f})? (s/n): ").lower() == 's':
        vazao_final_c = media_dre # Atribui a média à vazão
    else:
        vazao_final_c = float(input("Digite o valor manual para C (kg/h): ")) # Recebe valor manual

print("\n=== 2. RESULTADO ATUALIZADO ===")
res_atualizado = calcular_balanco(vazao_final_c) # Recalcula o balanço com a nova vazão
exibir_tabela(*res_atualizado) # Exibe a nova tabela

# Pergunta se o usuário quer ver o gráfico final de sensibilidade
if input("Deseja gerar o grafico para o resultado atualizado? (s/n): ").lower() == 's':
    gerar_grafico(vazao_final_c, media_dre) # Gera o gráfico com a nova variação (X)

print("\nRelatorio concluido.") # Fim do programa
