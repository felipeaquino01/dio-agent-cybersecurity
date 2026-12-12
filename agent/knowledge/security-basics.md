# Fundamentos de Cibersegurança

Base de conhecimento defensivo do DIO Agent para orientar análises de segurança, classificação de riscos e boas práticas em código e infraestrutura de laboratório.

---

## 1. Vulnerabilidade, Ameaça e Risco

Na análise de segurança, esses três termos têm papéis diferentes e complementares:

- **Vulnerabilidade:** é uma fraqueza, falha ou configuração inadequada em um sistema, código, processo ou arquitetura que pode ser explorada. Exemplo: concatenar diretamente a entrada do usuário em uma consulta SQL ou deixar uma porta administrativa exposta sem necessidade.
- **Ameaça:** é qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (por exemplo, um atacante automatizado varrendo a internet, um usuário mal-intencionado ou até um erro operacional).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, aos dados ou aos usuários.

> Em resumo: **não basta encontrar uma falha técnica**. Um profissional de segurança avalia se existe ameaça real, qual a chance de exploração e qual seria o estrago caso aconteça.

---

## 2. A Tríade CID (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto observa quais pilares da segurança seriam afetados:

- **Confidencialidade:** garante que a informação só seja acessada por pessoas ou sistemas autorizados. Exemplo de quebra: vazamento de senhas ou dados pessoais por SQL Injection.
- **Integridade:** garante que dados e sistemas não sejam alterados ou destruídos de forma não autorizada. Exemplo de quebra: alteração de permissões, adulteração de registros no banco de dados ou modificação de arquivos do servidor.
- **Disponibilidade:** garante que sistemas, serviços e dados estejam acessíveis quando necessários para usuários legítimos. Exemplo de quebra: derrubada de serviço por ataque de negação de serviço (DoS) ou exclusão de tabelas.

---

## 3. Avaliação de Impacto, Probabilidade e Severidade

Para comparar casos de forma consistente e priorizar correções, o agente classifica cada achado usando três dimensões:

- **Impacto:** o tamanho do dano caso a falha seja explorada (vazamento de dados sensíveis, tomada de controle do servidor, indisponibilidade total).
  - *Baixo / Médio / Alto / Crítico*
- **Probabilidade:** o quão fácil e provável é a exploração no contexto atual (exposição à internet, exigência de autenticação prévia, complexidade técnica, existência de exploits conhecidos).
  - *Baixa / Média / Alta*
- **Severidade:** prioridade resultante do cruzamento entre **Impacto** e **Probabilidade**:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

---

## 4. Frameworks de Referência na Análise Defensiva

- **OWASP Top 10:** lista os riscos de segurança mais críticos em aplicações web (como *Broken Access Control* e *Injection*).
- **CWE (Common Weakness Enumeration):** cataloga tipos específicos de fraquezas de software e configuração (por exemplo, `CWE-89` para SQL Injection).
- **MITRE ATT&CK:** base de conhecimento que descreve táticas e técnicas reais usadas por adversários (por exemplo, `T1190 - Exploit Public-Facing Application`), útil para entender **como** o ataque funciona e **como detectá-lo e bloqueá-lo**.

---

## 5. Boas Práticas de Segurança

1. **Consultas parametrizadas (Prepared Statements):** nunca monte comandos SQL, comandos de shell ou queries concatenando texto digitado pelo usuário. Separe código de dados usando parâmetros (`?`, `:param`, `$1`).
2. **Validação e sanitização de entradas:** trate toda entrada externa como não confiável; valide tipo, tamanho, formato e valores esperados no servidor.
3. **Princípio do Menor Privilégio:** usuários, aplicações e serviços devem ter apenas as permissões mínimas necessárias para cumprir sua função.
4. **Defesa em profundidade:** não dependa de uma única barreira. Combine código seguro, autenticação forte, firewall, logs e segmentação de rede.
5. **Gestão segura de credenciais e segredos:** nunca deixe senhas, chaves de API ou tokens no código-fonte. Use variáveis de ambiente ou cofres de segredos e armazene senhas de usuários com algoritmos de hash modernos e salgados (como Argon2 ou bcrypt).
6. **Redução da superfície de ataque:** desative serviços não utilizados, feche portas desnecessárias no firewall (ex.: UFW em servidores Linux) e mantenha sistema operacional e dependências atualizados.
7. **Ética e uso em laboratório:** análises práticas, testes de validação e simulações devem ocorrer **exclusivamente em código próprio e ambientes de laboratório autorizados**.
