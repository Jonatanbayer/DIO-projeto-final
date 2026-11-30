# dio-projeto
# Skill: OWASP Code Review (owasp-code-review)

Este módulo adiciona ao agente de IA a capacidade de atuar como um mentor de segurança de aplicações (AppSec), realizando revisões didáticas de código-fonte com base no OWASP Top 10.

A Open Worldwide Application Security Project é uma fundação sem fins lucrativos e comunidade global criada em 2001 para melhorar a segurança de softwares. A organização publica guias, padrões e ferramentas abertas e gratuitas sobre segurança de aplicações web, APIs e sistemas.

---

## Sobre a Skill

Foi projetada para complementar a skill vulnerability analysis criado em aula.

### 1. Funcionalidade alinhada com segurança 
Elimina a ideia de priorizar que o código rode sem erros, o que muitas vezes resulta em sugestões perigosas (como desativar verificação SSL, usar MD5 ou liberar CORS para qualquer origem). Esta skill impõe regras explícitas para que a segurança nunca seja sacrificada.

### 2. Aprendizado de programação segura
Estudantes e desenvolvedores recebem feedback imediato sobre falhas como SQL Injection, XSS, IDOR e exposição de segredos no momento em que escrevem o código, aprendendo a corrigir o problema na raiz.

### 3. Separação entre comportamento e conhecimento
- SKILL.md: Define quando ativar a habilidade, como conduzir a explicação e quais limites éticos respeitar.
- knowledge: Fornece a base resumida do OWASP Top 10 e boas práticas de referência sem sobrecarregar o contexto principal do agente.

---

## Uso Ético e Responsável

Esta skill possui restrições integradas voltadas exclusivamente para análise defensiva, educação e correção de código. Ela não gera payloads de ataque direcionados a sistemas reais e incentiva que testes práticos sejam realizados apenas em ambientes locais ou plataformas autorizadas de estudo. Como foi explicado diversas vezes no curso.

