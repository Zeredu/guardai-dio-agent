# Fundamentos de segurança

Este arquivo reúne os conceitos que o agente usa para explicar ao estudante as análises da skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza no sistema que pode ser explorada.
- **Ameaça:** quem ou o que pode explorar essa fraqueza.
- **Risco:** a chance de isso acontecer combinada com o prejuízo que causaria.

**Analogia da casa:** a janela aberta é a vulnerabilidade, o ladrão no bairro é a ameaça, e o risco é a chance de ele entrar combinada com o tamanho do prejuízo. Fechar a janela não elimina o ladrão, mas reduz o risco.

**Risco = probabilidade x impacto.** É isso que a tabela de severidade da skill aplica.

**No caso do `app.py`:**

- **Vulnerabilidade:** a consulta SQL é montada por concatenação com o que o usuário digita.
- **Ameaça:** alguém na internet que envie uma entrada maliciosa.
- **Risco:** o vazamento da tabela de usuários.

## Tríade CIA

Os três princípios que a segurança busca proteger. A sigla vem do inglês: *Confidentiality, Integrity, Availability*.

- **Confidencialidade:** só quem tem permissão pode ver os dados. Exemplo de quebra: vazamento de senhas.
- **Integridade:** os dados não são alterados indevidamente. Exemplo de quebra: alguém muda o próprio saldo ou a própria nota.
- **Disponibilidade:** o sistema funciona quando é necessário. Exemplo de quebra: um DDoS tira o site do ar, ou um ransomware bloqueia os arquivos.

Uma SQL Injection pode atingir os três: ler dados sigilosos, alterar registros e apagar tabelas. Isso ajuda a justificar um impacto alto e, quando a probabilidade também é alta, a severidade "Crítica".

## Como classificar a severidade

A escala usada está em `skills/vulnerability-analysis/SKILL.md`.

Dois termos que aparecem em relatórios e varreduras:

- **CVSS:** padrão de mercado que dá uma nota de 0 a 10 à gravidade técnica de uma vulnerabilidade.
- **CVE:** o "RG" de uma vulnerabilidade pública, no formato `CVE-ano-número`. Exemplo: `CVE-2021-44228`, a Log4Shell.

## Vulnerabilidades comuns

Para conhecer outras categorias, consulte o OWASP Top 10, lista de referência dos principais riscos em aplicações web.

### SQL Injection

- **O que é:** a entrada do usuário é interpretada como parte do comando SQL, e não como simples dado.
- **Exemplo simples:** é como um formulário em que, no campo "nome", alguém escreve uma ordem e o atendente a cumpre. No `app.py`, isso é possível porque o texto digitado é concatenado na consulta.
- **Como prevenir:** usar consultas parametrizadas, que enviam o comando e os dados separadamente. Como reforço, validar a entrada e limitar as permissões do usuário do banco.

### XSS (Cross-Site Scripting)

- **O que é:** um script injetado em uma página é executado no navegador de quem a visita.
- **Exemplo simples:** alguém publica um comentário contendo código, e o site o executa em vez de mostrá-lo como texto. Isso pode permitir agir em nome da vítima.
- **Como prevenir:** escapar os dados ao exibi-los, manter ativo o escape automático do template e usar uma Content Security Policy (CSP) como camada extra.

### Credenciais fracas ou no código

- **O que é:** senhas fáceis de adivinhar, senhas padrão nunca trocadas ou segredos escritos no código-fonte.
- **Exemplo simples:** é como deixar a chave debaixo do tapete. Uma senha enviada ao GitHub continua no histórico mesmo depois de apagada do arquivo.
- **Como prevenir:** usar senhas longas e únicas, ativar o MFA, limitar tentativas de login e guardar segredos em variáveis de ambiente ou em um cofre. Se um segredo vazou, é preciso trocá-lo, não só apagá-lo.

### Serviço exposto sem necessidade

- **O que é:** um serviço ou porta acessível a mais pessoas do que deveria.
- **Exemplo simples:** em um servidor Ubuntu, um banco de dados que só a aplicação local usa aceita conexões de toda a internet. É uma porta da casa que ninguém usa, mas que está destrancada.
- **Como prevenir:** desativar o que não é usado, fazer serviços internos escutarem só em `localhost` e restringir o acesso com firewall.

## Boas práticas

- **Consultas parametrizadas:** nunca monte SQL concatenando a entrada do usuário.
- **Menor privilégio:** dê a cada usuário e serviço só as permissões necessárias.
- **Atualizações:** mantenha o sistema e as dependências em dia.
- **Segredos fora do código:** não versione senhas, e inclua o `.env` no `.gitignore`.
- **Firewall:** bloqueie por padrão e libere só o necessário.
- **Logs:** registre acessos e erros, sem gravar senhas ou dados sensíveis.
- **Backup:** faça cópias regulares e teste a restauração.