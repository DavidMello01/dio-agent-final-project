# Roteiro para tirar os prints (evidências)

Rode o agente (`hermes`) num terminal aberto **na pasta do projeto** e tire print de cada etapa. Salve as imagens nesta pasta (`docs/evidencias/`) e referencie no README.

1. **Análise do app.py.** Prompt: "Você é especialista em AppSec. Analise `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."
2. **Nova varredura.** Prompt: "Analise `lab/app_seguro.py` e confirme se o SQL Injection foi mitigado."
3. **Perguntas de contexto.** Prompt: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?" O agente deve perguntar o contexto antes de sugerir comandos.
4. **Comparação (opcional).** A mesma pergunta do passo 3 num chat genérico, sem o DIO Agent.
5. **Outro cenário (opcional).** Uma configuração insegura, para ver o formato fixo de impacto, probabilidade e severidade.

Evidência já incluída: [`teste-sql-injection.txt`](teste-sql-injection.txt), saída real do teste que prova a falha em `app.py` e a mitigação em `app_seguro.py`.
