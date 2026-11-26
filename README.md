
TODO LIST BACKEND
1. Sobre o projeto
O Todo List Backend é uma API desenvolvida em Python com FastAPI, criada
para gerenciar tarefas e usuários. O sistema permite cadastrar usuários,
realizar login, criar e consultar tarefas e acompanhar informações por
meio de análises.

O projeto utiliza uma arquitetura em camadas, separando as
responsabilidades para facilitar a manutenção e a organização do código.

Arquitetura em camadas
API/Rotas: recebe as requisições e retorna as respostas.
Services: concentra as regras de negócio.
Repositories: realiza as operações no banco de dados.
Models: representa as tabelas do banco.
Schemas: valida e organiza os dados de entrada e saída.
Core: reúne configurações, segurança e tratamento de exceções.
2. Pré-requisitos e instalação
Para executar o projeto localmente, é necessário ter:

Python 3.13 ou superior;
Visual Studio Code ou outro editor;
Git (opcional);
Ambiente virtual Python.
Instalação
Clone ou abra a pasta do projeto e acesse o terminal.

Crie o ambiente virtual:

python -m venv .venv
Ative no Windows:

.venv\Scripts\Activate.ps1
Instale as dependências:

pip install -r requirements.txt
Execute a API:

uvicorn app.main:app --reload --port 8001
Acesse a documentação interativa:

API: http://127.0.0.1:8001
Swagger: http://127.0.0.1:8001/docs
3. Banco de dados
O projeto utiliza SQLAlchemy para realizar a comunicação com o banco de
dados.

SQLite
O SQLite é utilizado no desenvolvimento local. Ele armazena os dados em
um arquivo no próprio computador, dispensando a instalação de um
servidor de banco de dados.

PostgreSQL no Render
A utilização do PostgreSQL no Render está prevista para uma futura
implantação do projeto.

Para essa etapa, será necessário criar um banco PostgreSQL no Render,
configurar a variável de ambiente de conexão (DATABASE_URL) e garantir
que a aplicação esteja preparada para utilizar essa configuração.

Status: o projeto ainda não está publicado no Render.

4. Autenticação
A API utiliza autenticação por token JWT para proteger as operações que
exigem um usuário autenticado.

Como obter o token
Acesse POST /usuarios/login.
Informe as credenciais cadastradas.
Envie a requisição.
Copie o token retornado.
Como enviar o token
No Swagger:

Clique em Authorize.
Informe o token de acesso.
Confirme a autorização.
As rotas protegidas passam a receber o token no cabeçalho:

Authorization: Bearer SEU_TOKEN
Caso o token não seja enviado, a API pode retornar:

{
  "detail": "Token de acesso ausente."
}
5. Endpoints da API
Método Endpoint Função

GET / Verifica o funcionamento da API
POST /usuarios Cadastra um usuário
POST /usuarios/login Realiza o login
GET /usuarios/me Consulta o usuário autenticado
POST /tasks Cadastra uma tarefa
GET /tasks Lista as tarefas do usuário
GET /tasks/{tarefa_id} Consulta uma tarefa específica
PATCH /tasks/{tarefa_id} Atualiza uma tarefa
DELETE /tasks/{tarefa_id} Exclui uma tarefa
GET /tasks/resumo Apresenta um resumo das tarefas
GET /tasks/analytics Apresenta dados e análises

Os endpoints protegidos exigem autenticação. A documentação Swagger
apresenta os parâmetros e os modelos de requisição disponíveis.

6. Contrato JSON
A API utiliza JSON para receber e devolver informações.

Os dados são validados por meio dos schemas do Pydantic, que ajudam a
garantir que as informações estejam no formato esperado.

Exemplo de resposta de erro:

{
  "detail": "Token de acesso ausente."
}
Os campos obrigatórios e opcionais de usuários e tarefas devem ser
consultados nos modelos apresentados pelo Swagger (/docs), que
representa o contrato atualizado da API.

7. Análises do Analytics
O módulo Analytics utiliza Pandas para organizar e analisar os dados das
tarefas.

O endpoint principal é:

GET /tasks/analytics

Também aceita o parâmetro dias, que define o período de análise.

Exemplo:

GET /tasks/analytics?dias=7

A resposta apresenta informações como:

Total de tarefas;
Quantidade de tarefas concluídas;
Taxa de conclusão;
Conclusões dentro do período;
Quantidade de tarefas concluídas por dia;
Tarefas pendentes separadas por prioridade.
Exemplo de estrutura da resposta
{
  "total": 10,
  "concluidas": 2,
  "taxa_conclusao": 20,
  "concluidas_na_janela": 1,
  "concluidas_por_dia": [],
  "pendentes_por_prioridade": {}
}
Os valores são apenas ilustrativos. A resposta real depende das tarefas
cadastradas e do período consultado.

8. Integração com o front-end
A integração entre o front-end e o back-end ainda será realizada.

A API está sendo preparada para fornecer os dados necessários às
funcionalidades da aplicação.

Função do front-end Endpoint relacionado

Cadastro de usuário POST /usuarios
Login POST /usuarios/login
Dados do perfil GET /usuarios/me
Criar tarefa POST /tasks
Listar tarefas GET /tasks
Visualizar tarefa GET /tasks/{tarefa_id}
Editar tarefa PATCH /tasks/{tarefa_id}
Excluir tarefa DELETE /tasks/{tarefa_id}
Resumo das tarefas GET /tasks/resumo
Gráficos e indicadores GET /tasks/analytics

A comunicação será feita por requisições HTTP, com envio e recebimento
de dados em JSON. Nas operações protegidas, o front-end deverá enviar o
token JWT.

9. Limitações conhecidas
O projeto ainda está em desenvolvimento.
A API ainda não foi publicada no Render.
A utilização do PostgreSQL em ambiente de produção está prevista.
A integração com o front-end ainda será realizada.
O contrato detalhado dos campos deve ser conferido na documentação
Swagger.
A execução atual depende da configuração correta do ambiente e do
banco de dados.
10. Histórico de desenvolvimento --- 14 dias
Dia Atividades desenvolvidas

1 Organização inicial do projeto e
definição da estrutura.

2 Configuração do ambiente Python e
instalação das dependências.

3 Criação da aplicação com FastAPI.

4 Configuração da conexão com o banco
de dados.

5 Desenvolvimento dos modelos e
estruturas de dados.

6 Criação dos schemas para validação
das informações.

7 Desenvolvimento das rotas de
usuários.

8 Implementação da autenticação e
segurança com JWT.

9 Desenvolvimento das funcionalidades
de tarefas.

10 Organização das camadas de serviços
e repositórios.

11 Correção de erros de importação e
relacionamento entre módulos.

12 Implementação e validação dos
recursos de resumo e Analytics.

13 Testes dos endpoints pelo Swagger e
ajustes no funcionamento da API.

14 Organização da documentação,
planejamento da integração com o
front-end e preparação para futuras
etapas de implantação.
Status atual: API em desenvolvimento local, com autenticação,
gerenciamento de tarefas, resumo e Analytics. Integração com o front-end
e publicação em ambiente de produção ainda pendentes.