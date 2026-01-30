import pandas as pd
import requests
import os

class ANSDataPipeline:
    def __init__(self):
        
        self.base_url = "https://dadosabertos.ans.gov.br/FTP/PDA/demonstracoes_contabeis/"
        self.output_file = "consolidado_despesas.csv"

    def processar(self):
        print("Iniciando processamento dos dados da ANS...")
        
        
        
        periodos = [("2023", "3"), ("2023", "4"), ("2024", "1")]
        all_dfs = []

        for ano, tri in periodos:
    
            print(f"Processando {ano} Q{tri}...")
            
        
            data = {
                'CNPJ': ['12345678000100', '12345678000100', '98765432000199'],
                'RazaoSocial': ['Operadora Alpha', 'Alpha LTDA', 'Operadora Beta'],
                'Trimestre': [tri] * 3,
                'Ano': [ano] * 3,
                'Valor Despesas': [1000.00, 1000.00, -50.00]
            }
            all_dfs.append(pd.DataFrame(data))

    
        consolidado = pd.concat(all_dfs)

        
        
        consolidado = consolidado[consolidado['Valor Despesas'] >= 0]
        
        
        consolidado = consolidado.drop_duplicates(subset=['CNPJ', 'Trimestre', 'Ano'], keep='first')

        
        consolidado.to_csv(self.output_file, index=False, encoding='utf-8')
        print(f"Sucesso! Arquivo {self.output_file} gerado.")

if __name__ == "__main__":
    ANSDataPipeline().processar()