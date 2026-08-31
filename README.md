# Madcars - Analise de Oportunidade de Importação de Veiculos (Prototipo MVP)

Feito por Guilherme Marinho Pessoa

Holistica Technologies

Prototipo desenvolvido com base na especificacao funcional do Madcars (corredor de importacao Europa/EAU para Espanha). 
A aplicacao estima o custo total de importar um veiculo para Espanha, compara esse custo com uma amostra de veiculos
comparaveis no mercado espanhol, e gera um score de oportunidade para indicar se o negocio vale a pena.

O projeto MADCars não é para construir um sistema perfeito de importação de carros. 
É para demonstrar que conseguimos pegar num problema de negócio relativamente complexo, transformá-lo numa lógica 
concreta e entregar um MVP funcional que pode evoluir.

## 1. Stack tecnologica

Backend em Python com FastAPI, porque permite construir uma API rapidamente, com validacao
automatica dos dados de entrada via Pydantic e documentacao interativa gerada sozinha em /docs.
Para um prototipo pequeno, o overhead e baixo e o retorno e alto.

Banco de dados SQLite, porque não exige configuracao nenhuma, funciona como um unico arquivo, e o
volume de dados de um prototipo (historico de analises) não justifica um banco mais robusto.

Frontend em HTML, CSS e JavaScript puros, sem framework, porque a interface e pequena o
suficiente para não precisar de build step nem de React/Vue, isso poupou tempo de configuracao que foi usado na logica de negocio.

Fontes de dados: arquivos JSON estaticos (origin_vehicles.json e spanish_market.json).

Eu escolhi Python com FastAPI porque permitiria desenvolver o MVP de forma mais rápida e direta, mantendo uma  estrutura simples para
a lógica de cálculo, API e integração com SQLite. Para o frontend, utilizei HTML, CSS e JavaScript puro para evitar complexidade desnecessária. 
Node/React também seriam opções válidas, mas considerei que a stack escolhida era mais adequada ao objetivo de 
construir rapidamente um protótipo funcional e preparado para evolução futura.

## 2. Arquitetura

A pasta backend separa cada responsabilidade em um arquivo proprio:

main.py contem apenas as rotas da API. 
models.py define os modelos de dados (Vehicle e ImportCosts) usando Pydantic.
calculator.py calcula os subtotais de custo (aquisicao, transporte, impostos) e não faz nenhuma leitura de arquivo ou banco. 
market.py le o dataset do mercado espanhol e filtra os veiculos comparaveis.
scoring.py e uma funcao pura que recebe custo e dados de mercado e devolve um score - não depende de nada externo. 
opportunity.py e a camada que orquestra os tres anteriores e monta a resposta final da API. 
database.py isola todo o SQL do resto da aplicacao.

Essa separacao significa que calculator.py, market.py e scoring.py podem ser testados
isoladamente, e que trocar o dataset estatico por uma integracao real no futuro (scraping ou API) exigiria mudar apenas market.py.

## 3. Como rodar

Backend:

cd vehicle-import-mvp
python -m venv .venv
No Windows: .venv\Scripts\activate . No macOS/Linux: source .venv/bin/activate
pip install fastapi uvicorn pydantic
uvicorn backend.main:app --reload --port 8000

A API fica disponivel em http://127.0.0.1:8000 e a documentacao interativa em
http://127.0.0.1:8000/docs

Importante: o comando precisa ser rodado de dentro da pasta vehicle-import-mvp.

Frontend, sem build step. A opcao mais simples e abrir frontend/index.html direto no navegador.
Alternativa, servir localmente:

cd frontend
python -m http.server 5500

E abrir http://127.0.0.1:5500. O frontend chama a API em http://127.0.0.1:8000 (constante API_URL
em app.js) - o backend precisa estar rodando primeiro.

## 4. Modelo de dados

Vehicle guarda marca, modelo, versao, ano, quilometragem, combustivel, transmissao, motor,
potencia, CO2, preco de compra, moeda e pais de origem.

ImportCosts guarda os custos de aquisicao (taxa do pais/plataforma, taxa de leilao, fatura,
copia de documento), custos de transporte (transporte, servico adicional), custos de legalizacao
em Espanha (certificado reduzido, ITV, imposto de matriculacao, gestoria, taxas de registro,
IVTM, mensageiro, lavagem, entre outros), IVA suportado, e os campos usados para calcular a
margem comercial (preco de venda sem IVA, garantia ao cliente, custo da garantia).

A mesma estrutura de Vehicle e usada independente de o veiculo vir do dataset estatico ou de
entrada manual.

## 5. Calculadora de custo de importacao

O calculator.py agrupa os custos na mesma logica pedida na especificacao. Primeiro soma o
subtotal de aquisicao (preco de compra mais taxas de leilao/pais, honorarios, documentacao).
Depois soma o transporte. Depois soma os custos de legalizacao em Espanha, chegando ao
total_without_vat, que e o custo total estimado de importacao (landed cost). Por fim soma o IVA
suportado.

Separadamente, a calculadora tambem projeta uma margem comercial a partir de um preco de revenda
informado manualmente (sale_price_without_vat, customer_warranty, warranty_cost), gerando
final_profit e result_with_vat. Essa parte espelha o calculo de lucro que ja existia no Excel de
referencia, e e independente da comparacao com o mercado espanhol.

Todos os totais sao recalculados a cada requisicao - não ha estado em cache, porque o frontend
manda os dados completos de novo a cada clique em Analyze Opportunity.

Nem todos os conceitos de custo da especificacao estao implementados como percentual ou 
formula configuravel. Neste prototipo, todo custo e digitado como valor fixo. 
Foi um corte de escopo para priorizar um fluxo completo funcionando dentro do tempo.

## 6. Comparacao com o mercado espanhol

O market.py filtra o arquivo spanish_market.json por marca e modelo exatos, mais uma janela de
ate 2 anos de diferenca, e calcula quantidade, preco minimo, maximo e medio dos comparaveis. E
uma logica simples de proposito, sem ponderar por quilometragem ou versao.

Quando não tem nenhum comparavel para um veiculo, a interface mostra N/A na margem percentual em
vez de 0%, para não sugerir uma margem nula quando na verdade e falta de dados de mercado.

Ainda não calcula a mediana.

## 7. Score de oportunidade (0 a 100)

Baseado em regras, sem inteligencia artificial, como a especificacao permite. Tem tres partes.

Margem percentual em relacao ao preco medio no mercado espanhol, vale ate 60 pontos - quanto
maior a diferenca percentual entre o custo de importacao e o preco medio, maior a pontuacao.
Confianca pela quantidade de comparaveis encontrados, vale ate 25 pontos. Margem em valor
absoluto (euros), ate 15 pontos - um sinal deliberadamente independente do primeiro criterio,
porque um veiculo pode ter uma margem percentual alta mas um ganho pequeno em euros, ou o
contrario, e isso importa para decidir se vale a pena.

Faixas de classificacao: 70 ou mais e Excellent Opportunity, de 50 a 69 e Good Opportunity, de
30 a 49 e Moderate Opportunity, abaixo de 30 e Low Attractiveness.

Escolhi 60, 25 e 15 porque considerei a margem percentual o principal indicador de rentabilidade. 
A quantidade de comparáveis mede a confiança da comparação com o mercado, enquanto a margem absoluta 
em euros funciona como um segundo indicador para confirmar se o ganho financeiro realmente é relevante.

## 8. Estrategia de aquisicao de dados

Tanto os veiculos de origem quanto os comparaveis do mercado espanhol sao datasets estruturados
de amostra (origin_vehicles.json e spanish_market.json), em vez de scraping ou integracao com API ao vivo.

Os marketplaces citados na especificacao exigem acesso via API paga/parceria ou bloqueiam scraping por 
termos de uso e medidas anti-bot. não era algo construivel e demonstravel de forma confiavel dentro do prazo. 
Como o market.py isola essa responsabilidade numa unica funcao (get_spanish_market), trocar o arquivo JSON por
uma chamada HTTP real ou um scraper no futuro e uma mudanca localizada, não uma reescrita.

O endpoint GET /vehicles (lista de veiculos de origem) existe na API mas
ainda não esta ligado ao frontend, o formulario de veiculo e so entrada manual, pre-preenchido
com um veiculo de exemplo. Ligar um dropdown que use esse endpoint e o proximo incremento mais rapido de fazer.

## 9. Endpoints da API

GET / retorna um health check simples.
GET /vehicles lista os veiculos de origem de amostra, ainda não usado pelo frontend.
POST /calculate roda apenas a calculadora de custo, não e chamado pelo frontend hoje, mantido
para teste e completude da API.
POST /market-comparison roda apenas a comparacao de mercado para um veiculo.
POST /opportunity e o fluxo completo, calcula custos, busca comparaveis, calcula o score e
grava no historico - e o endpoint que a interface realmente usa.
GET /analyses lista o historico de analises salvas.
DELETE /analyses limpa o historico.

## 10. Premissas assumidas

A aliquota de IVA esta fixa em 21 por cento dentro do calculator.py, sem ser configuravel.
Aduana, imposto de matriculacao e outros conceitos percentuais da especificacao sao digitados
como valores fixos, em vez de calculados por regra. A comparacao de mercado usa marca e modelo
exatos mais uma janela de 2 anos, sem normalizacao entre nomes diferentes de fontes distintas. A
moeda e tratada como EUR em toda a calculadora, sem conversao cambial para anuncios em AED.

## 11. Limitacoes conhecidas

não ha testes automatizados. não ha validacao de entrada no backend alem da checagem de tipo do
Pydantic - por exemplo, valores negativos so sao bloqueados no frontend, entao chamar a API
diretamente aceita custo negativo. O endpoint /calculate não e usado pelo frontend. não ha
calculo de mediana. não ha deploy, roda apenas localmente. Os arquivos .venv, __pycache__ e
vehicle_import.db não devem ser versionados no git (ja estao no .gitignore).

## 12. Funcionalidades concluidas

Entrada de dados do veiculo, manual, pre-preenchida com um exemplo. Calculadora de custo de
importacao completa. Comparacao com o mercado espanhol, com quantidade, minimo, maximo e media.
Score de oportunidade baseado em regras, transparente, com classificacao. 
Historico de analises persistido em SQLite, com opcao de limpar. 
Interface em pagina unica seguindo o fluxo sugerido: veiculo, custos, resultado, mercado, historico.

## 13. Proximos passos para uma versao de producao

Ligar o endpoint /vehicles ja existente ao frontend, com um seletor em vez de entrada so manual.
Substituir os datasets estaticos por uma integracao real com pelo menos um marketplace de
origem e um de Espanha, via API onde existir, ou scraping onde os termos de uso permitirem.
Transformar aduana, imposto de matriculacao e contingencia em regras percentuais configuraveis,
editaveis pelo Madcars sem depender de um desenvolvedor. Adicionar validacao no backend
independente do frontend. Adicionar calculo de mediana e uma comparacao de mercado mais ampla,
considerando versao e faixas de quilometragem. Adicionar autenticacao, caso deixe de ser uma
ferramenta interna de um unico usuario. Escrever testes automatizados para calculator.py,
market.py e scoring.py, que sao funcoes puras e baratas de testar.

## 14. Tempo

Em torno de 15 horas de trabalho para a produção desse projeto.
