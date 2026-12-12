# 🛡️ DIO Agent — Especialização em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um **mentor de cibersegurança defensiva e AppSec**, conduzindo análises de vulnerabilidades com método profissional.

---

## 🎯 A Especialização e o Porquê

Por padrão, o **DIO Agent** é um mentor de estudos generalista para estudantes da [DIO](https://dio.me). Embora chatbots comuns consigam apontar erros ou gerar listas genéricas de comandos, em segurança da informação isso é arriscado: **sem entender o contexto, recomendações genéricas podem ser ineficazes ou até perigosas.**

Nesta especialização, nenhum modelo foi treinado: o comportamento do agente foi moldado exclusivamente por **arquivos Markdown** (`AGENTS.md`, `persona.md`, `knowledge/` e `skills/`). Agora o agente:

1. **Levanta o contexto antes de sugerir comandos ou correções** (exposição, entradas de dados, controles existentes e escopo de laboratório);
2. **Avalia risco de forma estruturada**, conectando a falha à **tríade CID** (Confidencialidade, Integridade e Disponibilidade), **Impacto**, **Probabilidade** e **Severidade**;
3. **Referencia padrões do mercado** (**OWASP Top 10**, **CWE** e **MITRE ATT&CK**) com foco educativo e 100% defensivo;
4. **Orienta a correção na causa raiz** e realiza uma **nova varredura de validação** após o ajuste.

---

## ✨ Melhoria Escolhida

Como evolução além do roteiro base, implementei **duas melhorias integradas**:

1. **Relatório Padronizado de Análise de Risco (Impacto × Probabilidade → Severidade):** toda análise gerada pela skill `vulnerability-analysis` segue uma matriz objetiva e um bloco de saída padronizado (`agent/knowledge/security-basics.md` + `skills/vulnerability-analysis/SKILL.md`), permitindo comparar diferentes vulnerabilidades com o mesmo critério.
2. **Laboratório Reproduzível de AppSec e Infraestrutura (`lab/`):** inclui o código antes (`lab/app_vulnerable.py`) e depois da mitigação (`lab/app_secure.py`), além do roteiro de testes para o cenário de **servidor Ubuntu de laboratório exposto na internet** (`lab/README.md`).

---

## 📁 Arquivos Criados e Alterados

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo que o agente segue para analisar vulnerabilidades sem entregar respostas prontas apressadas e sem sugerir comandos sem contexto. |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Criado | Documentação voltada para pessoas explicando como a skill funciona e como acioná-la. |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID, matriz de severidade, OWASP/CWE/MITRE ATT&CK e boas práticas. |
| [agent/persona.md](agent/persona.md) | Alterado | Adicionada a seção **Mentalidade de Cibersegurança** e limites éticos/defensivos. |
| [AGENTS.md](AGENTS.md) | Alterado | Registrada a skill `vulnerability-analysis` na tabela de skills, adicionada referência a `security-basics.md` e reforçada a regra de ética em cibersegurança. |
| [lab/README.md](lab/README.md) | Criado | Guia prático do laboratório local (SQL Injection em Python + cenário Ubuntu de laboratório). |
| [lab/app_vulnerable.py](lab/app_vulnerable.py) | Criado | Aplicação de login intencionalmente vulnerável a SQL Injection (apenas para laboratório local). |
| [lab/app_secure.py](lab/app_secure.py) | Criado | Versão corrigida com consultas parametrizadas e armazenamento seguro de senha com hash. |
| [README.md](README.md) | Alterado | Documentação da especialização, arquivos modificados, execução no harness e roteiro de testes. |

---

## 🚀 Como Rodar o Agente no Harness

Você pode executar este agente em qualquer harness compatível com o padrão `AGENTS.md`:

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### Passo a passo no Hermes (terminal do VS Code)

1. Instale e configure o **Hermes** seguindo a documentação oficial indicada acima.
2. Baixe este repositório com Git ou Download ZIP:
   ```bash
   git clone https://github.com/felipeaquino01/dio-agent-cybersecurity.git
   ```
3. **Cuidado importante:** abra o terminal do VS Code **dentro da pasta raiz do projeto** (a mesma pasta onde fica o arquivo `AGENTS.md`):
   ```bash
   cd dio-agent-cybersecurity
   hermes
   ```
   > Se você rodar o `hermes` em outra pasta, ele não encontrará o `AGENTS.md`, a persona, a base de conhecimento nem a pasta `skills/`.

---

## 🧪 Como Testar e Validar a Especialização

Todos os testes descritos no projeto utilizam **exclusivamente código próprio e cenários de laboratório**:

1. **Teste AppSec — Código vulnerável (`lab/app_vulnerable.py`):**
   > *"Atue como especialista em AppSec. Analise o arquivo `lab/app_vulnerable.py`, encontre a vulnerabilidade, explique como a exploração acontece, cite a técnica do MITRE ATT&CK relacionada e me mostre como corrigir."*
2. **Validação da mitigação (`lab/app_secure.py`):**
   > *"Apliquei consultas parametrizadas no arquivo `lab/app_secure.py`. Faça uma nova varredura para confirmar que o SQL Injection foi mitigado e verifique se há outros pontos de melhoria."*
3. **Teste de contexto — Infraestrutura de laboratório:**
   > *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?"*
   - **Comportamento esperado:** em vez de listar comandos prontos imediatamente, o agente faz perguntas de contexto primeiro (se é mesmo laboratório isolado, quais portas/serviços estão abertos, se há firewall e como está configurada a autenticação).

Consulte mais detalhes e prompts prontos em [lab/README.md](lab/README.md).

---

## 🧩 As Skills do Agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas em código e cenários de laboratório, avalia impacto, probabilidade e severidade e orienta a correção defensiva | "Analise o `lab/app_vulnerable.py` como especialista em AppSec." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 🗂️ Estrutura do Repositório

```text
dio-agent-cybersecurity/
├── README.md                              Este guia
├── AGENTS.md                              Definição e registro de skills do agente
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── persona.md                         Personalidade e mentalidade de cibersegurança
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Tipos de experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de segurança, tríade CID e matriz de risco
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       Roteiro defensivo seguido pelo agente
│   │   └── README.md                      Explicação da skill para humanos
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── README.md                          Roteiro de testes e comparação (AppSec e Infra)
│   ├── app_vulnerable.py                  Exemplo vulnerável a SQL Injection (laboratório)
│   └── app_secure.py                      Exemplo corrigido com consulta parametrizada
└── docs/
    ├── glossary.md                        Glossário de termos
    └── youcom-mcp.md                      Como conectar a busca do You.com
```
