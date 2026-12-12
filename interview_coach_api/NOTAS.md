# NOTAS do projeto: Interview Coach (API de treino de entrevistas)

Como usar: um bloco por dia, no topo o mais recente. Nunca escrever chave ou senha aqui.
Modelo de bloco: Fiz / Parei / Amanhã.

## Decisões (não esquecer)
- Provedor de IA: Gemini (plano gratuito). A chave fica no .env como GEMINI_API_KEY.
- Modelo que funcionou: gemini-3.1-flash-lite. O gemini-4-hydrogen foi lento e deu 503 (alta demanda).
- Nome do modelo em variável no topo do arquivo, para trocar em um lugar só.
- Só dados inventados nos testes (o plano gratuito usa o conteúdo para melhorar os produtos do Google).
- Treino direcionado nos pontos fracos fica para depois da v1 (fatia 10).
- Pydantic (schema) fica para depois, para comparar com o prompt.
- A IA fica isolada em um arquivo só (ia_service.py), para trocar de provedor sem mexer nas rotas.

## 09/12 (amanhã)
Antes de codar (sem código):
- Confirmar o commit e o push de hoje, e marcar o 0.1 e o 0.2 na lista da seção 7 do formulário.
- Explicar com minhas palavras: por que a mesma resposta pode receber notas diferentes, o que a rubrica muda e o que entra no prompt de nota (pergunta, resposta e rubrica). Só depois escrever o código.
Objetivo: 0.3, a IA dá uma nota coerente e repetível.
Fazer (só dados inventados):
- Uma pergunta de entrevista inventada e 3 respostas: ruim ("não sei"), média e boa.
- A rubrica no prompt: 0 a 3, 4 a 6 e 7 a 10.
- A IA devolve nota (número) e comentario (texto), sempre nesse formato.
- Rodar a mesma resposta 5 vezes com um for e guardar as notas em uma lista.
Pronto quando:
- A nota da mesma resposta varia no máximo 1 ponto nas 5 rodadas.
- A resposta ruim fica até 3 e a boa passa de 7.
- Commit, push e este bloco preenchido (Fiz / Parei / Amanhã).
Fiz:
Parei:
Amanhã:

## 08/12
Fiz:
- Rodei 4 currículos no for e guardei os dicionários em resultados.
- O hydrogen deu 503, troquei para o flash-lite e funcionou.
- As 6 chaves vieram iguais nos 4 currículos, e os tipos certos (2 str e 4 list).
- Juliana (campos em branco): as listas vieram [], sem inventar nada.
- 5º currículo sem objetivo: objetivo_profissional veio None.
- 0.2 fechado.
Aprendi:
- Método (objeto.metodo()) e função (funcao(valor)): .keys() é método, type() e len() são funções.
- Dentro do for, a variável da volta (resultado) é um item; o plural (resultados) é a lista inteira.
Parei: início do 0.3 (nota da IA).
Amanhã: 0.3. Escrever a pergunta e 3 respostas inventadas (ruim, média, boa) e uma rubrica de nota.

## 06/12
Fiz:
- Lista curriculos com 3 textos separados e o for que chama a IA uma vez por currículo.
- append para guardar cada dicionário em resultados.
Erro que aprendi: print dentro do for roda a cada volta; para rodar só no fim, não pode estar recuado.
Parei: conferir as chaves e os tipos.

## 05/12
Fiz:
- Primeiro commit e push no GitHub (o endereço do origin tem que ser a URL completa, começando com https://github.com/).
- 0.1 fechado.
- Comecei o 0.2: prompt de extração com 6 chaves (nome_completo, objetivo_profissional, formacao_academica, conhecimentos_tecnicos, experiencia_profissional, habilidades_comportamentais).
Aprendi: json.loads transforma o texto da IA em dicionário.
