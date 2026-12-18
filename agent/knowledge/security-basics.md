# Fundamentos de segurança

Base de conhecimento para a skill `vulnerability-analysis`. Leia quando a conversa envolver segurança.

## Conceitos-chave

- **Vulnerabilidade:** uma fraqueza num sistema, código ou configuração que pode ser explorada. Ex.: consulta SQL montada com texto digitado pelo usuário.
- **Ameaça:** algo ou alguém que pode explorar a fraqueza (um atacante, um malware, até um erro humano).
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano causado. Sem vulnerabilidade, ameaça sozinha não vira risco; sem ameaça, vulnerabilidade tem risco baixo.
- **Ativo:** o que se quer proteger (dados, serviço, credenciais, reputação).
- **Exploração:** o uso efetivo de uma vulnerabilidade.
- **Mitigação:** ação que reduz o risco, mesmo sem eliminar a falha.

Analogia: a porta destrancada é a vulnerabilidade, o ladrão é a ameaça, e o risco é a chance de ele entrar multiplicada pelo que há de valor dentro da casa.

## Tríade CIA

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| Confidencialidade | Só quem deve vê, vê? | Vazamento de dados de usuários |
| Integridade | Os dados são fiéis e não foram alterados indevidamente? | Alteração de saldo ou de registros |
| Disponibilidade | O sistema está acessível quando preciso? | Ataque que derruba o serviço, ransomware |

Toda falha afeta pelo menos um pilar. Dizer qual ajuda a medir o impacto.

## Como avaliar um risco

- **Impacto:** o que se perde se a falha for explorada (olhe a tríade CIA e a sensibilidade do ativo).
- **Probabilidade:** quão fácil e provável é a exploração neste contexto (exposição à internet, exige autenticação, há proteção?).
- **Severidade:** a combinação dos dois. Impacto alto com probabilidade alta é crítico; impacto alto com probabilidade baixa pede atenção, mas não pânico.
- O contexto muda tudo: a mesma falha em laboratório isolado e em servidor público tem severidades diferentes.

## Classificações úteis

- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89 para SQL Injection).
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes (ex.: T1190, exploração de aplicação exposta ao público).
- **OWASP Top 10:** lista das categorias mais comuns de risco em aplicações web (injeção é uma delas).

Cite o código só se tiver certeza. Na dúvida, diga que precisa conferir na fonte oficial.

## Boas práticas

- **Validar e parametrizar entradas.** Nunca montar SQL, comandos ou HTML juntando texto do usuário. Use consultas parametrizadas.
- **Privilégio mínimo.** Cada conta e serviço com só o acesso de que precisa.
- **Defesa em camadas.** Não depender de uma única proteção.
- **Reduzir a superfície de ataque.** Fechar portas e desligar serviços que não são usados.
- **Atualizar.** Manter sistema e dependências com correções de segurança aplicadas.
- **Autenticação forte.** Senhas guardadas com hash e sal (bcrypt, argon2), nunca em texto puro; MFA quando possível; trocar credenciais padrão.
- **Registrar e monitorar.** Logs permitem detectar e investigar incidentes.
- **Backup testado.** Ter cópia e saber restaurar.
- **Não expor segredos.** Chaves e senhas fora do código e do repositório.

## Ética e legalidade

Teste apenas o que é seu ou o que você tem autorização por escrito para testar. Acessar sistemas de terceiros sem permissão é crime, mesmo "só para ver". Pratique em laboratório próprio.
