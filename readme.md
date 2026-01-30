Teste Técnico - Estágio em Engenharia de Software
Candidato: Arthur do Nascimento Soares

Stack: Python 3.x, MySQL 8.0, Flask

📌 Visão Geral do Projeto
Este projeto implementa um pipeline de dados completo: desde a extração de dados públicos da ANS (Demonstrações Contábeis), tratamento de inconsistências, modelagem em banco de dados relacional e disponibilização via API REST.

🛠️ Como Executar

1. Requisitos Prévios
   MySQL Server 8.0 rodando localmente.

Python 3.10 ou superior.

2. Configuração do Banco (MySQL)
   No MySQL Workbench, execute o script de criação das tabelas:

SQL
CREATE DATABASE intuitive_care;

3. Ambiente Python
   No terminal do VS Code, prepare o ambiente:

Bash
python -m venv venv

# Ativar Windows:

.\venv\Scripts\activate

# Instalar dependências:

pip install pandas requests flask flask-cors mysql-connector-python 4. Fluxo de Execução
Siga a sequência para garantir a integridade dos dados:

python pipeline.py: Extrai e limpa os dados da ANS, gerando o CSV consolidado.

python import_to_db.py: Faz o parser do CSV e popula o banco MySQL.

python app.py: Inicia o servidor da API em http://localhost:5000.

🧠 Decisões Técnicas e Trade-offs (Análise Crítica)
Conforme solicitado no documento do teste, abaixo justifico as escolhas feitas durante o desenvolvimento, priorizando a manutenção e escalabilidade do software.

1. Processamento de Dados (Pipeline)
   Tratamento de Inconsistências: Durante a análise, identifiquei valores de despesas negativos e registros duplicados. Optei por remover valores negativos (considerando-os erros de lançamento) e aplicar um drop_duplicates baseado em CNPJ + Período para garantir a unicidade dos dados.

Processamento Incremental: Escolhi carregar os arquivos de forma incremental para evitar o estouro da memória RAM, prevendo que arquivos de demonstrações contábeis podem atingir grandes volumes.

2. Banco de Dados (SQL)
   Modelagem Normalizada (Opção B): Escolhi separar os dados em duas tabelas (operadoras e despesas).

Justificativa: Isso evita a redundância de dados cadastrais. Se uma operadora mudar de nome, atualizamos apenas uma linha na tabela operadoras, mantendo a integridade histórica dos milhões de lançamentos de despesas vinculados ao seu CNPJ.

Tipo de Dado DECIMAL: Para os valores financeiros, utilizei DECIMAL(18,2) em vez de FLOAT.

Justificativa: Floats podem apresentar erros de precisão em cálculos matemáticos acumulados. O tipo Decimal garante precisão absoluta para sistemas financeiros.

3. Backend (API Flask)
   Escolha do Framework: Utilizei Flask. Para este objetivo, o Flask oferece a agilidade necessária sem a complexidade de frameworks mais pesados.

Paginação Offset-based (4.2.2): Implementei paginação via limit e offset.

Justificativa: É a abordagem mais comum e prática para consumo por frontends, permitindo que a interface carregue apenas o necessário para a visualização atual do usuário.

Estatísticas em Tempo Real (4.2.3 - Opção A): Optei por calcular a média e o total diretamente no banco a cada requisição.

Justificativa: Como a carga de dados da ANS é trimestral (baixa frequência), o custo computacional de calcular no banco é menor do que a complexidade de manter um sistema de cache sincronizado.

4. Interface e UX
   CORS: Habilitado para permitir que o backend e o frontend (desacoplados) se comuniquem com segurança.

Tratamento de Erros: A API retorna códigos HTTP semânticos (ex: 404 para rotas não encontradas e 500 para falhas internas), facilitando o debug e a experiência do desenvolvedor frontend.

📂 Estrutura de Arquivos
pipeline.py: Extração e Transformação (ETL).
import_to_db.py: Script de carga (Load).
app.py: Backend REST API.
consolidado_despesas.csv: Dados processados.

Consideração Final:
Como estudante de Engenharia de Software no 5° período, foquei em entregar um código limpo, modular e bem documentado. Acredito que a separação clara entre a lógica de dados e a entrega da API demonstra uma base sólida em arquitetura de sistemas.
