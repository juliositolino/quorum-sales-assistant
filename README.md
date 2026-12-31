# Quorum Sales Assistant — v1.1.0

Copiloto interno de vendas para qualquer consultor autorizado da Quorum. Fonte única em `skills/consultor-vendas/`; plataforma independente. O assistente orienta; usuário revisa e envia as mensagens. Não inclui API, credenciais, dados de leads ou custos e margens.

## Estrutura
- `skills/consultor-vendas/SKILL.md`: instruções operacionais e índice das referências.
- `references/` dentro da skill: conhecimento institucional, catálogo, financiamento, playbook, Kommo, treinamento Fechamento Invertido adaptado à Quorum e exemplos fictícios.
- `platforms/chatgpt/plugin.json`: manifesto Agent Plugins 1.0.
- `assets/quorum-icon.png`: ícone oficial do site para o cartão e o seletor de conversa do plugin ChatGPT.
- `platforms/claude/README.md`: orientação de instalação.
- `scripts/build.py`: cria os ZIPs em dist.
- `tests/`: validação automatizada e cenários de comportamento.

## Construção e validação
Python 3, sem dependências externas para o build:
```sh
python3 scripts/build.py
python3 tests/validate.py
```
Os arquivos de saída são `dist/quorum-chatgpt-v1.1.0.zip` e `dist/quorum-claude-v1.1.0.zip`. O ZIP ChatGPT é um plugin privado com manifesto e ícone; o ZIP Claude é uma Agent Skill independente. Não são intercambiáveis. A versão 1.1.0 incorpora o treinamento aprovado e preserva o ícone da 1.0.2. O plugin privado existente foi atualizado separadamente pelo Plugin Creator, com autorização do proprietário; os arquivos salvos foram conferidos com a fonte compartilhada. A validação comportamental nas plataformas continua pendente.

No Windows, use `python` no lugar de `python3` quando esse for o nome do interpretador instalado. Os textos usam UTF-8 e quebras de linha LF. Consulte [AGENTS.md](AGENTS.md) para as instruções de desenvolvimento, manutenção e versionamento. Os ZIPs originais na raiz são artefatos históricos; novas gerações ficam em `dist/`, ignorado pelo Git.

A validação automatizada cobre manifesto, referências, integridade e equivalência dos pacotes com a fonte. Os [cenários comportamentais](tests/cenarios.md) exigem execução manual em cada plataforma; não são aprovados pelo teste estrutural nem validam acesso ao Kommo ou regras financeiras atuais.

## Uso no ChatGPT
Crie/instale o plugin privado pelo Plugin Creator a partir do ZIP ChatGPT quando a conta permitir. O proprietário compartilha o plugin conforme o ambiente e permissões disponíveis. Habilite o plugin Quorum e forneça o contexto do atendimento por mensagem, resumo ou print. Nome, ID e consulta ao Kommo não são requisitos para começar. Exemplos: “O cliente perguntou se pode financiar no nome do pai. Como respondo?”, “Só a mensagem”, “Gere uma nota de resumo para o Kommo”. Mantenha um chat por atendimento.

Quando precisar de dados do CRM, disponibilize o plugin/conector Kommo instalado e autenticado na sessão atual. Consulte apenas a conta autorizada da Quorum e os dados que o conector efetivamente fornecer, como cadastro, notas e tarefas. Não use navegador nem automação de interface para acessar o Kommo ou extrair conversas; se faltar histórico de mensagens, forneça resumo ou print. Para atendimento ativo, o assistente orienta próxima tarefa com ação, motivo e prazo: retorno combinado ou referência ajustável de um a dois dias. Isso é recomendação, não criação automática; ações externas continuam exigindo autorização. Notas para registro são geradas somente a pedido.

## Condução comercial
Diagnóstico de contexto, dor/desejo, consequências e cenário ideal; antídotos pertinentes antes da proposta; valor curto e seguro; espaço para resposta; esclarecimentos/negociação e agendamento de visita ou apresentação do projeto. Espelhamento e confirmações naturais acompanham o atendimento, sem perguntas repetidas ou busca mecânica de "sins". A fonte operacional é [Fechamento Invertido adaptado à Quorum](skills/consultor-vendas/references/fechamento-invertido.md), baseada nas anotações e orientações revisadas e aprovadas pelo responsável, sem reprodução integral do curso.

## Uso no Claude
Consulte [instruções do pacote](platforms/claude/README.md). A skill é portátil, mas a instalação, o conector Kommo e permissões dependem do produto e da conta; não há garantia de equivalência. Testar antes da adoção.

## Atualização
Edite a fonte única, revise e teste. Confirme catálogo, regras e condições dinâmicas. Não inclua dados pessoais, credenciais ou materiais de terceiros sem autorização. Atualize a versão no manifesto, changelog e referências de versão, gere os ZIPs novamente e publique/compartilhe somente conforme autorização. Git privado não implica sincronização automática com plataformas; atualizar o plugin instalado é uma ação separada. A atualização privada da 1.1.0 preservou a identidade, os metadados de publicação e o acesso privado; esses dados específicos da conta ficam fora do Git. Permanecem pendentes: checklist oficial de documentos, critérios de encerramento sem resposta/número de tentativas, limites e responsáveis por condições especiais, alcance do argumento de entrada sem encargos e refinamento do perfil ideal. Sem validação externa de regras financeiras nesta entrega.

## Distribuição
Repositório privado, acesso somente autorizado. ZIP é backup e pacote para instalação quando suportada. Não publique o repositório nem os pacotes; mantenha o conhecimento comercial restrito à equipe. A titularidade do conteúdo do curso deve ser respeitada. Não inclua dados reais em testes.
