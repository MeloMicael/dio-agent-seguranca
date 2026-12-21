# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

---

## 🛡️ Especialização deste projeto: mentor de segurança de código

Este repositório evolui o DIO Agent para conduzir **análises de segurança como um profissional**: perguntando antes de agir, explicando o risco de cada falha e guiando o estudante até a correção, sem entregar tudo pronto.

### Por que essa especialização

Segurança é um assunto em que o erro custa caro e quase nunca é ensinado no começo. Um agente que pergunta o contexto, prioriza as falhas e explica o porquê ajuda o estudante a criar o hábito de pensar em segurança desde o primeiro código. O foco é 100% defensivo.

### O que foi criado ou alterado

| Arquivo | Tipo | O que mudou |
|---------|------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Skill (novo) | Processo passo a passo: perguntar o contexto, procurar falhas, explicar uma por vez, conduzir à correção e confirmar o aprendizado |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Documentação (novo) | Visão geral da skill, tabela de falhas e limites |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Conhecimento (novo) | Referência de princípios, vulnerabilidades comuns, checklist e glossário |
| [`agent/persona.md`](agent/persona.md) | Persona (alterado) | Nova seção "Especialização: mentor de segurança" |
| [`AGENTS.md`](AGENTS.md) | Definição (alterado) | Skill registrada na tabela e conhecimento registrado na base |
| [`agent/app.py`](agent/app.py) | Código analisado (novo) | Função de login revisada com a ajuda do agente |

### Como rodar o agente

1. Instale um harness da lista [abaixo](#1️⃣-instale-um-harness) (ex.: Claude Code, Hermes ou Antigravity).
2. Abra no harness a pasta do projeto, a que tem o `AGENTS.md`.
3. Peça uma análise, por exemplo: *"Meu código de login está seguro? Pode revisar o `agent/app.py`?"*
4. O agente vai perguntar o contexto (o que o código faz, que dados protege, se é seu ou de laboratório) antes de analisar.

### A melhoria escolhida: login seguro

O `agent/app.py` implementa um login com as proteções que o agente ensina:

- consulta SQL parametrizada, contra SQL Injection;
- senha guardada como hash PBKDF2-SHA256 com sal aleatório e 600.000 iterações, nunca em texto puro;
- comparação em tempo constante com `hmac.compare_digest`;
- validação de tipo e tamanho de usuário e senha;
- erro de banco registrado em log e resposta genérica "Acesso Negado", sem vazar detalhes.

### Evidências

**O agente (Hermes) rodando no projeto.** Ele carrega o `AGENTS.md` e as skills da pasta.

![Hermes iniciado na pasta do projeto](docs/images/hermes-iniciado.png)

**O agente pergunta antes de agir.** Diante de "tenho um servidor no Ubuntu exposto na internet, não sei por onde começar", o agente lê `SKILL.md`, `persona.md` e `security-basics.md`, sugere só comandos de leitura, avisa para remover dados sensíveis antes de compartilhar a saída, recusa mexer no firewall por enquanto e pergunta a função do servidor.

![Hermes lendo a skill e fazendo perguntas de contexto](docs/images/perguntas-de-contexto.png)

**A skill criada.**

![SKILL.md da skill vulnerability-analysis](docs/images/skill-md.png)

![README da skill vulnerability-analysis](docs/images/readme-da-skill.png)

### Uso responsável

Os testes usam apenas código e servidores do próprio autor, de laboratório. A skill não cria malware nem exploits e recusa ajudar com sistemas de terceiros.

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Ajuda a encontrar e corrigir falhas de segurança no seu código | "Meu código de login está seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   ├── app.py               Exemplo de login seguro usado na análise
│   └── knowledge/           O que o agente sabe (DIO e fundamentos de segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
