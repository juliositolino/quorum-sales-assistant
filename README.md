# Quorum Sales Assistant — v1.0.0

Copiloto interno de vendas para qualquer consultor autorizado da Quorum. Fonte única em `skills/consultor-vendas/`; plataforma independente. O assistente orienta; usuário revisa e envia as mensagens. Não inclui API, credenciais, dados de leads ou custos e margens.

## Estrutura
- `skills/consultor-vendas/SKILL.md`: instruções operacionais e índice das referências.
- `references/` dentro da skill: conhecimento institucional, catálogo, financiamento, playbook, Kommo, método reservado e exemplos.
- `platforms/chatgpt/plugin.json`: manifesto Agent Plugins 1.0.
- `platforms/claude/README.md`: orientação de instalação.
- `scripts/build.py`: cria os ZIPs em dist.
- `tests/`: validação automatizada e cenários de comportamento.

## Construção e validação
Python 3, sem dependências externas para o build:
```sh
python3 scripts/build.py
python3 tests/validate.py
```
Os arquivos de saída são `dist/quorum-chatgpt-v1.0.0.zip` e `dist/quorum-claude-v1.0.0.zip`. O ZIP ChatGPT é um plugin privado com manifesto; o ZIP Claude é uma Agent Skill independente. Não são intercambiáveis.

## Uso no ChatGPT
Crie/instale o plugin privado pelo Plugin Creator a partir do ZIP ChatGPT quando a conta permitir. O proprietário compartilha o plugin conforme o ambiente e permissões disponíveis. Habilite o plugin Quorum e instale, autentique e disponibilize o plugin/conector do Kommo na sessão atual. Consulte apenas a conta autorizada da Quorum. Um chat por lead; informe nome ou ID. Exemplos: “Analise o lead 123 e sugira a resposta”, “Só a mensagem”, “Gere uma nota de resumo para o Kommo”. Sem conector, forneça histórico manual.

## Uso no Claude
Consulte [instruções do pacote](platforms/claude/README.md). A skill é portátil, mas a instalação, o conector Kommo e permissões dependem do produto e da conta; não há garantia de equivalência. Testar antes da adoção.

## Atualização
Edite a fonte única, revise e teste. Confirme catálogo, regras e condições dinâmicas. Não inclua dados pessoais, credenciais ou materiais de terceiros sem autorização. Atualize a versão no manifesto, changelog e referências de versão, gere os ZIPs novamente e publique/compartilhe somente conforme autorização. Git privado não implica sincronização automática com plataformas; atualize o plugin instalado separadamente. Cadência, checklist e critérios complementares de encerramento do playbook ainda precisam ser fornecidos; método Fechamento Invertido aguarda material autorizado. Sem validação externa do financiamento nesta entrega. 

## Distribuição
Repositório privado, acesso somente autorizado. ZIP é backup e pacote para instalação quando suportada. Não publique o repositório nem os pacotes; mantenha o conhecimento comercial restrito à equipe. A titularidade do conteúdo do curso deve ser respeitada. Não inclua dados reais em testes.
