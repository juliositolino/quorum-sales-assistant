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
