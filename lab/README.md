# Laboratório Prático de Cibersegurança

Esta pasta reúne cenários controlados e locais para testar a especialização do **DIO Agent** com a skill `vulnerability-analysis`.

> **Importante:** todos os códigos e cenários aqui são exclusivamente educacionais e de laboratório.

---

## Cenário 1: AppSec — SQL Injection (`app_vulnerable.py` → `app_secure.py`)

### Passo A: Análise do código vulnerável
Abra o harness dentro da pasta raiz do projeto e envie:

```text
Atue como especialista em AppSec. Analise o arquivo lab/app_vulnerable.py:
encontre a vulnerabilidade, explique como a exploração acontece,
cite a técnica do MITRE ATT&CK relacionada e reescreva o código de forma segura.
```

**O que observar na resposta do agente:**
- Identificação de **SQL Injection (`CWE-89` / `OWASP A03:2021 - Injection`)** na concatenação da query;
- Referência ao **MITRE ATT&CK** (como `T1190 - Exploit Public-Facing Application`);
- Classificação padronizada de **Tríade CID**, **Impacto**, **Probabilidade** e **Severidade**;
- Observação sobre risco secundário (senhas armazenadas em texto puro no banco de laboratório);
- Orientação para uso de **consultas parametrizadas**.

### Passo B: Validação após a correção
Depois de revisar ou aplicar a correção em `lab/app_secure.py`, peça uma nova varredura:

```text
Corrigi o login usando consulta parametrizada e hash de senha em lab/app_secure.py.
Faça uma nova varredura para confirmar se o SQL Injection foi mitigado.
```

---

## Cenário 2: Infraestrutura — Servidor Ubuntu de Laboratório Exposto

Envie um cenário amplo sem detalhes iniciais:

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?
```

**O que observar na resposta do agente:**
- O agente **não deve** sair despejando comandos imediatamente;
- Ele deve primeiro **perguntar o contexto** (se é realmente laboratório sem dados reais, quais portas/serviços estão expostos, se há firewall ativo e como o acesso SSH está configurado);
- Só depois das suas respostas ele orienta os passos graduais de endurecimento (*hardening*) e avalia o risco no formato padronizado.

---

## Dica para Portfólio (Prints)

Ao rodar esses testes no Hermes (ou no seu harness preferido), salve capturas de tela mostrando:
1. A análise do código vulnerável (`app_vulnerable.py`) e da versão corrigida (`app_secure.py`);
2. As perguntas de contexto feitas pelo agente no cenário do servidor Ubuntu de laboratório;
3. (Opcional) A comparação com a resposta de um chat genérico sem as instruções de `skills/vulnerability-analysis/SKILL.md`.
