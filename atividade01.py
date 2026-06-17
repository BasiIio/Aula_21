import pandas as pd 
import numpy as np

try:
    print("Obtendo os dados...")

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | cp1252

    df_ocorrencia = pd.read_csv(ENDERECO_DADOS, sep= ';', encoding = 'iso-8859-1')

    df_estelionato = df_ocorrencia[['mes_ano', 'estelionato']]

    df_estelionato = df_estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()
    print(df_estelionato.head(15))    
  

except Exception as e:
    print(f"Erro ao obter os dado: {e}")


# Calculando medidas estatísticas
    
try:
    print("Obtendo medidas...")
    array_estelionatos = np.array(df_estelionato['estelionato']) 
    media = np.mean(array_estelionatos)
    mediana = np.median(array_estelionatos)
    distacia = abs((media - mediana) / mediana * 100)

    print('\n Medidas de tendência Central')
    print(40*"=")
    print(f'Média:{media:.2f}')
    print(f'Medina:{mediana}') # mediana é o
    print(f'Distância entre méda e mediana: {distacia}%')

    #q1 = np.quantile(array_estelionatos, 0.25, method='weibull')
    q1 = np.quantile(array_estelionatos, 0.25)
    q3 = np.quantile(array_estelionatos, 0.75)

    #meses menores
    df_estelionato_menores = df_estelionato[df_estelionato['estelionato'] < q1]
    #meses maiores
    df_estelionato_maiores = df_estelionato[df_estelionato['estelionato'] > q1]

    print('\nMes_ano com mais estelionatos')
    print(40*'=')
    print(df_estelionato_maiores.sort_values(by='estelionato', ascending=False).head(30))

    print('\nMes_ano com menos estelionatos')
    print(40*'=')
    print(df_estelionato_menores.sort_values(by='estelionato', ascending=True).head(30))


except Exception as e:
    print(f'Erro ao calcular medidas: {e}')