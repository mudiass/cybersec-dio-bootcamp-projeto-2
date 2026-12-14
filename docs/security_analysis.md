# Analise de seguranca

## Ransomware

A simulacao aplica Fernet apenas a bytes ficticios mantidos em memoria. Nenhum
arquivo do sistema e lido, criado ou alterado.

As defesas principais sao backups isolados, menor privilégio, controle de
alteracoes em massa e monitoramento de processos.

## Keylogger

A demonstracao usa uma sequencia fixa de eventos ficticios. Nao instala hooks,
nao le entradas reais, nao inicia automaticamente e nao transmite dados.

As defesas incluem gerenciamento de permissoes, EDR, bloqueio de bibliotecas
de captura nao autorizadas e conscientizacao.

## SMTP

O envio exige configuracao explicita por variaveis de ambiente. Credenciais nao
devem ser colocadas no codigo ou no repositorio. A mensagem contem apenas texto
de teste.
