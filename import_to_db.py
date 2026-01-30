import pandas as pd
import mysql.connector

def importar_dados():
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': '1234',
        'database': 'intuitive_care'
    }

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        df = pd.read_csv('consolidado_despesas.csv')

        print("Inserindo dados no banco...")
        for _, row in df.iterrows():
        
            sql_op = "INSERT IGNORE INTO operadoras (cnpj, razao_social, uf) VALUES (%s, %s, %s)"
            cursor.execute(sql_op, (row['CNPJ'], row['RazaoSocial'], 'SP')) 

            
            sql_desp = "INSERT INTO despesas (cnpj_operadora, ano, trimestre, valor_despesa) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql_desp, (row['CNPJ'], row['Ano'], row['Trimestre'], row['Valor Despesas']))
        
        conn.commit()
        print("Dados importados com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        if conn.is_connected():
            conn.close()

if __name__ == "__main__":
    importar_dados()