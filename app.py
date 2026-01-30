from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import errorcode

app = Flask(__name__)


CORS(app)


db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234', 
    'database': 'intuitive_care'
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as err:
        print(f"Erro de conexão: {err}")
        return None

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        "status": "online",
        "projeto": "Sistema de Gestão de Operadoras - ANS",
        "candidato": "Estagiário de Engenharia de Software",
        "endpoints": {
            "listagem_operadoras": "/api/operadoras?page=1&limit=10",
            "estatisticas_gerais": "/api/estatisticas"
        }
    }), 200

@app.route('/api/operadoras', methods=['GET'])
def listar_operadoras():
    

    try:
    
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 10))
        offset = (page - 1) * limit

        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Falha na conexão com o banco de dados"}), 500
        
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM operadoras ORDER BY razao_social ASC LIMIT %s OFFSET %s"
        cursor.execute(query, (limit, offset))
        operadoras = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) as total FROM operadoras")
        total_registros = cursor.fetchone()['total']

        cursor.close()
        conn.close()

        return jsonify({
            "metadata": {
                "total": total_registros,
                "page": page,
                "limit": limit,
                "total_pages": (total_registros + limit - 1) // limit
            },
            "data": operadoras
        }), 200

    except Exception as e:
        return jsonify({"error": f"Erro interno: {str(e)}"}), 500

@app.route('/api/estatisticas', methods=['GET'])
def obter_estatisticas():
   
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Erro de conexão"}), 500
            
        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT 
                SUM(valor_despesa) as total_despesas,
                AVG(valor_despesa) as media_despesas,
                COUNT(*) as total_lancamentos
            FROM despesas
        """
        cursor.execute(query)
        resumo = cursor.fetchone()

        cursor.close()
        conn.close()
        return jsonify(resumo), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.errorhandler(404)
def handle_404(e):
    return jsonify({"error": "Endpoint não encontrado. Verifique a documentação na raiz (/). "}), 404

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=True)