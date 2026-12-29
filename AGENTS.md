# Desenvolvimento e manutenção — Quorum Sales Assistant

## Escopo e fonte de conhecimento

- Copiloto comercial interno da Quorum Construtora, versão inicial 1.0.0.
- Leia `README.md` e `CHANGELOG.md` antes de alterar o projeto.
- A fonte única compartilhada por ChatGPT e Claude é `skills/consultor-vendas/`.
  Edite o `SKILL.md` e suas referências nessa pasta; nunca mantenha cópias de
  conhecimento específicas por plataforma.
- `platforms/chatgpt/plugin.json` contém os metadados do pacote ChatGPT;
  `platforms/claude/README.md` descreve a instalação da Agent Skill no Claude.
- `scripts/build.py` empacota a fonte; `tests/validate.py` valida a estrutura e
  a equivalência dos pacotes. `tests/cenarios.md` contém os testes manuais.
- A estrutura da 1.0.0 está finalizada. Nas versões seguintes, limite alterações
  ao escopo solicitado pelo usuário e preserve as tags de versões anteriores.

## Regras de conteúdo e integrações

- Preserve o repositório privado e restrinja o acesso aos materiais e pacotes
  às pessoas autorizadas. Não altere sua visibilidade.
- Não armazene credenciais, tokens, senhas, arquivos `.env`, dados pessoais de
  leads, históricos reais do CRM, custos ou margens no Git ou nos ZIPs.
  Use somente exemplos fictícios em testes e documentação.
- O Kommo é uma dependência externa, instalada, autenticada e habilitada pelo
  usuário na sessão atual. Este projeto não implementa uma API Kommo nem
  incorpora credenciais. Testes estruturais não exigem acesso ao CRM.
- O contexto pode vir de mensagens, resumos ou prints, sem consulta obrigatória
  ao CRM. Nunca use navegador ou automação de interface para acessar o Kommo
  ou extrair conversas; use somente os dados disponíveis no conector e peça
  contexto ao consultor quando faltar histórico de mensagens.
- O assistente orienta; o usuário revisa e envia mensagens. Preserve as regras
  de autorização explícita para ações externas definidas na skill.
- Não invente conteúdo do Método Fechamento Invertido. Mantenha a referência
  reservada até receber material autorizado e validado pelo responsável.
- Não complete lacunas de catálogo, financiamento, cadência ou critérios
  comerciais com suposições. Registre pendências e solicite conteúdo oficial.
- Gerar pacotes e fazer push não atualiza o plugin instalado. Não crie,
  substitua nem altere o plugin privado já publicado sem autorização explícita
  do proprietário para essa ação.

## Desenvolvimento e validação

Requer Python 3, sem dependências externas. Execute os comandos na raiz:

```sh
python scripts/build.py
python tests/validate.py
git diff --check
```

Use `python3` se esse for o nome do interpretador disponível. No PowerShell,
um interpretador em caminho absoluto pode ser executado com
`& 'C:\caminho\python.exe' scripts/build.py`. Não versione caminhos específicos
da máquina, ambientes virtuais ou dependências locais.

- Mantenha textos em UTF-8 e quebras de linha LF, conforme `.gitattributes`.
  Especifique `encoding="utf-8"` em leituras e gravações de texto em Python.
- Gere os pacotes antes de executar a validação. Os arquivos esperados são
  `dist/quorum-chatgpt-v<versão>.zip` e `dist/quorum-claude-v<versão>.zip`.
- O pacote ChatGPT contém `plugin.json` na raiz e a pasta
  `skills/consultor-vendas/`; o Claude contém `consultor-vendas/`, sem manifesto
  ChatGPT. Não acrescente uma pasta externa duplicada.
- O teste existente verifica metadados, referências, integridade dos ZIPs,
  caminhos internos e igualdade byte a byte com a fonte compartilhada.
- Não apresente o teste estrutural como validação do comportamento de um
  modelo, da instalação nas plataformas, das ferramentas Kommo ou das regras
  financeiras atuais. Para esses casos, execute os cenários manuais no ambiente
  autorizado e registre plataforma, modelo, versão, resultado e pendências,
  sem dados pessoais. Nunca declare um cenário não executado como aprovado.

## Git e versões

- Use Git CLI para status, diff, staging, commit, push e tags. Confira alterações
  locais existentes e preserve trabalho do usuário. Não use force push nem
  reescreva histórico ou tags publicadas.
- Revise os arquivos selecionados antes de cada commit, incluindo conteúdo
  sensível e arquivos gerados. `dist/`, caches e novos ZIPs são ignorados.
  Os três ZIPs originais na raiz são artefatos históricos já rastreados;
  não os substitua silenciosamente por builds locais.
- Use versionamento semântico. Em futuras versões, mantenha coerentes
  `platforms/chatgpt/plugin.json`, README, CHANGELOG, nomes dos pacotes e tag.
  Não incremente a versão apenas para finalizar a estrutura da 1.0.0.
- Antes de publicar uma tag, consulte as tags remotas. A tag `v1.0.0` deve
  identificar o commit validado de finalização; se já existir no remoto,
  preserve-a e informe qualquer divergência, sem mover ou recriar a tag.
- Push de fontes e tags depende da solicitação do usuário. Publicar ou atualizar
  um plugin é uma ação separada e exige a autorização indicada acima.
