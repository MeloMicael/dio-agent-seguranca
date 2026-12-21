# Fundamentos de segurança

Base de referência para o agente consultar ao ajudar estudantes com segurança de código. É material de **consulta**: use-o para conferir conceitos e boas práticas com precisão, não para despejar tudo sobre o estudante. Explique só o que a dúvida pede.

Usado principalmente pela skill `skills/vulnerability-analysis/SKILL.md`.

## Como usar esta referência

- Foco **defensivo**: proteger código e dados. Explique ataques só em alto nível, o suficiente para entender a falha.
- Adapte ao nível do estudante. Para iniciantes, comece pela analogia e só depois pelo termo técnico.
- Se a dúvida envolver versões, CVEs, recomendações recentes ou parâmetros que mudam com o tempo, confirme com a skill de pesquisa na web em vez de responder de memória.
- Não invente referências. As fontes confiáveis estão no final deste arquivo.

## Princípios gerais

| Princípio | Ideia em uma frase |
|-----------|--------------------|
| Nunca confie na entrada | Todo dado que vem de fora (formulário, URL, arquivo, API) deve ser validado. |
| Menor privilégio | Cada usuário e programa recebe só o acesso de que precisa. |
| Defesa em camadas | Não dependa de uma única proteção; combine várias. |
| Falhar de forma segura | Em caso de erro, negue o acesso por padrão. |
| Segredos fora do código | Senhas, chaves e tokens ficam em variáveis de ambiente ou cofres, nunca no repositório. |
| Simplicidade | Quanto mais simples o código, menos lugares para uma falha se esconder. |

## Vulnerabilidades comuns

### SQL Injection

- **O que é:** o atacante insere comandos SQL em um campo de entrada porque o código monta a consulta juntando texto.
- **Analogia:** um formulário em que a pessoa escreve uma instrução e o atendente obedece sem ler.
- **Sinal no código:** consulta com concatenação ou f-string, como `"... WHERE user = '" + usuario + "'"`.
- **Correção:** consultas parametrizadas, em que o dado vai separado do comando.

```python
# Vulnerável
cursor.execute(f"SELECT * FROM usuarios WHERE username = '{usuario}'")

# Seguro
cursor.execute("SELECT * FROM usuarios WHERE username = ?", (usuario,))
```

### Armazenamento de senhas

- **Regra:** nunca guardar senha em texto puro nem com hash rápido e sem sal (MD5, SHA-1, SHA-256 simples).
- **Use:** algoritmo feito para senhas, lento de propósito e com sal aleatório por usuário: Argon2, bcrypt, scrypt ou PBKDF2.
- **Sal:** valor aleatório único por senha, guardado junto do hash. Impede ataques com tabelas prontas e faz senhas iguais gerarem hashes diferentes.
- **Iterações (PBKDF2):** o número recomendado sobe com o tempo. Confira o valor atual na OWASP Password Storage Cheat Sheet.
- **Formato útil de armazenamento:** `algoritmo$iterações$sal$hash`, que permite aumentar o custo no futuro sem quebrar hashes antigos.

### Comparação insegura

- **Problema:** comparar hashes ou tokens com `==` pode vazar informação pelo tempo de resposta (ataque de temporização).
- **Correção:** comparação em tempo constante, como `hmac.compare_digest` em Python.

### Validação de entrada

- Valide **tipo, tamanho, formato e intervalo** antes de usar o dado.
- Prefira lista de valores permitidos (allowlist) a lista de valores proibidos.
- Limite o tamanho de campos para evitar abuso de memória e processamento.
- Validar no servidor é obrigatório. Validar no navegador é só conforto para o usuário.

### Vazamento de informação

- Mensagens de erro detalhadas (nome de tabela, caminho de arquivo, stack trace) ajudam quem ataca.
- **Boa prática:** mensagem genérica para o usuário e detalhes no log do servidor.
- Em login, não diga se o erro foi no usuário ou na senha: use uma mensagem única, como "Acesso Negado".

### Segredos no código

- Chaves de API, tokens e senhas fixos no código acabam no Git e ficam no histórico para sempre.
- Use variáveis de ambiente ou arquivo `.env` listado no `.gitignore`.
- Se um segredo vazou, **revogue e gere outro**. Apagar o commit não basta.

### XSS (Cross-Site Scripting)

- **O que é:** o site mostra texto do usuário como HTML e executa um script malicioso no navegador de outra pessoa.
- **Correção:** escapar a saída, usar o escape automático dos frameworks e evitar `innerHTML` com dados não confiáveis.

### Autenticação e sessão

- Limite tentativas de login (rate limiting) para dificultar adivinhação de senha.
- Use HTTPS sempre. Cookies de sessão com `HttpOnly` e `Secure`.
- Prefira autenticação em dois fatores quando possível.
- Não crie o seu próprio esquema de criptografia. Use bibliotecas consolidadas.

### Dependências

- Bibliotecas de terceiros também têm falhas. Mantenha-as atualizadas.
- Use ferramentas de verificação, como `pip-audit`, `npm audit` e Dependabot.
- Instale só pacotes de fontes confiáveis e confira o nome (existem pacotes falsos com nomes parecidos).

## Checklist rápido de revisão

1. Alguma consulta SQL é montada com texto concatenado?
2. Senhas são guardadas com hash lento e sal?
3. Hashes e tokens são comparados em tempo constante?
4. Toda entrada externa é validada (tipo e tamanho)?
5. Os erros mostrados ao usuário são genéricos?
6. Existe algum segredo escrito direto no código?
7. A saída exibida no navegador é escapada?
8. As dependências estão atualizadas?

## Glossário mínimo

| Termo | Significado simples |
|-------|---------------------|
| Hash | Resultado de uma função de mão única: dá para gerar do texto, mas não dá para voltar ao texto. |
| Sal (salt) | Valor aleatório misturado à senha antes do hash. |
| Criptografia | Embaralhar dados com uma chave, de forma que dê para desembaralhar depois. Diferente de hash. |
| Autenticação | Provar quem você é (login). |
| Autorização | Definir o que você pode fazer depois de logado. |
| Injection | Dado de entrada que o sistema interpreta como comando. |
| CVE | Identificador público de uma vulnerabilidade conhecida. |
| Superfície de ataque | Conjunto de pontos por onde um sistema pode ser atacado. |

## Exemplo no próprio projeto

O arquivo `agent/app.py` aplica várias dessas práticas na função de login: consulta parametrizada, PBKDF2-SHA256 com sal, `hmac.compare_digest`, validação de tipo e tamanho e erro genérico "Acesso Negado". Pode ser usado como exemplo de código seguro ao explicar os conceitos acima.

## Fontes confiáveis

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- OWASP Password Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- Documentação do Python, módulos `hashlib`, `hmac` e `secrets`: https://docs.python.org/3/

Para conteúdo da DIO sobre segurança da informação, oriente o estudante a procurar na plataforma (https://dio.me) e só cite nomes confirmados.
