# Fundamentos do OWASP Top 10

## O que é o OWASP
A OWASP (Open Worldwide Application Security Project) é uma comunidade sem fins lucrativos que publica os riscos mais críticos de segurança em aplicações web e APIs.

## Principais categorias (OWASP Top 10)

### A01 - Quebra de Controle de Acesso (Broken Access Control)
Quando um usuário consegue acessar dados ou executar ações fora da sua permissão (ex.: alterar o ID na URL para ver dados de outra pessoa).

### A02 - Falhas Criptográficas (Cryptographic Failures)
Exposição de dados sensíveis por falta de criptografia, uso de protocolos antigos (HTTP) ou armazenamento de senhas com algoritmos fracos (MD5, SHA-1).

### A03 - Injeção (Injection)
Envio de dados maliciosos através de formulários ou parâmetros que enganam o interpretador do sistema (ex.: SQL Injection, Command Injection e XSS).

### A04 - Design Inseguro (Insecure Design)
Falhas criadas ainda na fase de planejamento e arquitetura do sistema, antes mesmo de o código ser escrito (ex.: falta de limite de tentativas ou regras de negócio frágeis).

### A05 - Configuração Incorreta de Segurança (Security Misconfiguration)
Sistemas rodando com senhas padrão, mensagens de erro detalhadas expostas ao usuário, portas desnecessárias abertas ou permissões excessivas.

### A06 - Componentes Vulneráveis e Desatualizados
Uso de bibliotecas, frameworks ou dependências de terceiros que possuem falhas conhecidas (CVEs) sem atualização.

### A07 - Falhas de Identificação e Autenticação
Problemas no controle de login e sessão, como permitir senhas fracas, não usar MFA ou não invalidar tokens após o logout.

### A08 - Falhas de Software e Integridade de Dados
Atualizações de código, plugins ou pipelines de CI/CD que não verificam a origem nem a assinatura digital dos arquivos antes de executá-los.

### A09 - Falhas de Registro e Monitoramento de Segurança
Ausência de logs adequados ou falta de alertas que impeçam detectar e responder a um ataque em andamento.

### A10 - Falsificação de Solicitação do Lado do Servidor (SSRF)
Quando a aplicação busca uma URL fornecida pelo usuário sem validar o destino, permitindo que o invasor acesse serviços internos do servidor.

## Boas práticas de prevenção
- validar e sanitizar todas as entradas enviadas pelo usuário;
- utilizar consultas parametrizadas (Prepared Statements) no banco de dados;
- verificar permissões no backend a cada requisição;
- armazenar senhas com hashes fortes e modernos (Argon2 ou bcrypt);
- manter dependências e bibliotecas sempre atualizadas;
- ocultar detalhes técnicos em mensagens de erro em produção.

