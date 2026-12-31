# Registro de validação comportamental

## Feedback da versão 1.0.0

- Plataforma: ChatGPT, plugin instalado pelo usuário.
- Modelo e configuração: não informados.
- Evidência: resposta e relato enviados pelo usuário nesta conversa; não houve
  reprodução independente do atendimento. Dados de identificação do lead,
  links, transcrição real e informações do CRM não são armazenados aqui.
- Aspectos aceitos pelo usuário: confirmação inicial do contexto, mensagem
  sugerida e recomendação da etapa com justificativa.
- Ajustes solicitados: pedir contexto na abertura, sem exigir ID; aceitar
  resumo, mensagens e prints; separar títulos e conteúdo; depender do retorno
  do cliente para definir ações posteriores; gerar nota só quando solicitada.
- Restrição adicional: não acessar o Kommo nem extrair conversas por navegador
  ou automação de interface. Usar o conector e os dados disponíveis, como
  cadastro, notas e tarefas; pedir contexto ao consultor quando necessário.

## Versão 1.0.1

Correções aplicadas à fonte compartilhada e ao prompt inicial do pacote
ChatGPT. O proprietário autorizou a atualização do plugin privado existente
para a 1.0.1. Os cenários correspondentes em `cenarios.md` aguardam execução
nas plataformas; a geração e a validação estrutural dos pacotes não aprovam
o comportamento.

Validação local: geração dos ZIPs ChatGPT e Claude aprovada com Python 3.12.14;
`tests/validate.py` aprovado para manifesto, referências, integridade e
equivalência com a fonte compartilhada. `git diff --check` sem erros.

Atualização pelo Plugin Creator concluída no mesmo plugin, mantendo escopo
pessoal e visibilidade privada. A leitura após a atualização confirmou a versão
1.0.1, o inventário de dez arquivos e os manifestos iguais aos do pacote aplicado.
Os oito arquivos da skill foram conferidos byte a byte com a fonte compartilhada.
O pacote de atualização
preserva os metadados e o manifesto de compatibilidade da publicação existente;
esses dados da conta ficam fora do Git. Não houve teste independente do
comportamento em uma nova conversa.

## Versão 1.1.0 — conteúdo aprovado, comportamento pendente

O responsável revisou as dez aulas e aprovou a consolidação adaptada à Quorum
antes de autorizar a aplicação à fonte compartilhada. Essa aprovação é de
conteúdo; não constitui execução dos cenários comportamentais por um modelo.

Validação local com Python 3.12.14: geração dos ZIPs ChatGPT e Claude concluída;
`tests/validate.py` aprovado para manifesto, ícones, referências, integridade
e equivalência byte a byte dos pacotes com a fonte compartilhada.
Validação básica da skill pelo `quick_validate.py` da skill-creator aprovada.
Verificação complementar: textos compartilhados UTF-8/LF, 17 links relativos
resolvidos e versão coerente. `git diff --check` sem erros.

Plataformas/modelos: não executados nesta versão. Todos os cenários da 1.1.0
em `cenarios.md` seguem pendentes nas plataformas. Não foram validadas regras
financeiras atuais, aprovação bancária ou ferramentas Kommo. O CRM não foi
acessado. A preparação inicial dos pacotes não atualizou o plugin instalado.

Após autorização específica do proprietário, o Plugin Creator atualizou o
mesmo plugin privado para a 1.1.0. A leitura após atualização confirmou a nova
release e versão, o inventário de onze arquivos, os oito arquivos da skill
iguais à fonte compartilhada e os dois manifestos com apenas a versão alterada
em relação aos manifestos publicados na 1.0.2. Identidade, escopo pessoal,
visibilidade privada, prompts e apresentação foram preservados. O ícone e o
catálogo omitidos do arquivo parcial de atualização permaneceram no plugin.
Metadados específicos da conta e o pacote de atualização ficam fora do Git.
Essa verificação de fonte salva não comprova comportamento em nova conversa.

Material de apoio para consultores entregue separadamente em Word, com oito
páginas e exemplos fictícios. Design derivado da referência fornecida, mantida
intacta. O arquivo final foi exportado no Microsoft Word e as oito páginas
renderizadas foram inspecionadas; partes de estilo preservadas e metadados
conferidos para remover identificação do caso de referência. Essa conferência
é de conteúdo/diagramação do documento, não teste comportamental da skill.
