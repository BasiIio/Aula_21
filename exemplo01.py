import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# obtendo os dados      

try:
    print("Obtendo os dados...")

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | cp1252

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep= ';', encoding = 'iso-8859-1')

    # delimitar as variáveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]


    # agrupando e quantificando as variáveis quantitativas
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()

    #ordenando em ordem crescente

    df_roubo_veiculo = df_roubo_veiculo.sort_values(by = 'roubo_veiculo', ascending =False)



    #print(df_roubo_veiculo)

except Exception as e:
    print(f"Erro ao obter os dado: {e}")

# Obtendo as informações
    
try:
    print('Obtendo as informações a cerca dos roubos de veículos...')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculos = np.median(array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculos) / mediana_roubo_veiculos * 100)

    print('\nMedidas Centrais')
    print(40* '=')
    print(f'Média:  {media_roubo_veiculo:.2f}')
    print(f'Mediana:  {mediana_roubo_veiculos:.2f}')
    print(f'Distância entre média e mediana:  {distancia:.2f}')

    # Obtendo as quartis
    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)

    print('\nMedidas Centrais')
    print(40* '=')
    print(f'Q1:{q1}')
    print(f'Q2:{q2}')
    print(f'Q3:{q3}')

    # menores
    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]

    # maiores
    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]
    print('\nMunicípios com Mais Roubos')
    print(40*'=')
    print(df_roubo_veiculo_maiores)

    print('\nMunicípios com Menos Roubos')
    print(40*'=')
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo', ascending=True))

except Exception as e:
    print("Erro ao calcular informações...")


# Medidas de dispersão - amplitude total

try:
    # Amplitude total = valor_total - menor_valor   
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0, todos os dados são iguais
    # Quanto mais próximo do maior valor, amoir a dispersão

    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude = max - minimo

    print('\nMedidas de dispersão')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Minimo: {minimo}')
    print(f'Amplitude total: {amplitude}')




except Exception as e:
    print(f"Erro ao calcular Outlier")



try:
# IQR (Intervalo Interquartil)
# É a amplitude dos 50% dos dados mais centrais
# IQR = q3 - q1
# Ele ignora os valors mais extremos, max e min então fora
# Não sofre influência dos extremos
# Quanto mais próximo de zero, maior a homogeneidade dos dados
# Se for igual a 0, todos os dados são iguais
# Quanto mais próximo do maior valor, amoir a dispersão
    iqr = q3 - q1

    print(f"\nIQR: {iqr}")

    # limite inferir
    limit_inferior = q1 - (1.5 * iqr)

    # Limite superior
    limit_superior = q3 + (1.5 * iqr)

    # outiliers
    df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limit_superior]

    df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limit_inferior]

    print('\nMedidas')
    print(40*'=')
    print(f'Mínimo: {minimo}')
    print(f'Limite inferior: {limit_inferior}')
    print(f'Q1:{q1}')
    print(f'Q2:{q2}')
    print(f'Q3:{q3}')  
    print(f'IQR:{iqr}')
    print(f'Limite superior: {limit_superior}')
    print(f'Maximo: {maximo}')

    print('\nOutliers Superiores: ')
    print(40*'=')
    if len(df_roubo_veiculo_outliers_superiores) == 0:
        print("Não existe outliers superiores")
    else:
        print(df_roubo_veiculo_outliers_superiores)

    print('\nOutliers inferiores: ')
    print(40*'=')
    if len(df_roubo_veiculo_outliers_inferiores) == 0:
        print("Não existe outliers inferiores")
    else:
        print(df_roubo_veiculo_outliers_inferiores)

except Exception as e:
    print(f"Erro ao calcular Outlier")


# Visualizando os dados
try: 
    # mostrando cidades com maiores roubos
    plt.figure(figsize=(16, 8))
    df_roubo_veiculo_maiores = df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=True)

    plt.barh(df_roubo_veiculo_maiores['munic'], df_roubo_veiculo_maiores['roubo_veiculo'])
    plt.title('Cidade com maiores casos de roubos')
    plt.show()

except Exception as e:
    print(f"Erro a plotar gráfico: {e}")