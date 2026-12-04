# Fundamentos de segurança da informação

Este arquivo apresenta conceitos básicos para ajudar o estudante a entender problemas de segurança em sistemas e projetos de software.

## Conceitos fundamentais

- **Vulnerabilidade:** uma fraqueza em um programa, sistema ou processo que pode permitir um problema. Por exemplo, uma consulta ao banco de dados que mistura comandos SQL com texto digitado pela pessoa usuária.
- **Ameaça:** algo que pode causar dano ao sistema ou aos seus dados. Pode ser uma pessoa mal-intencionada, um erro humano, uma falha de equipamento ou um evento natural.
- **Risco:** a possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar impacto. Para avaliar o risco, considere a chance de isso acontecer e o tamanho do dano no contexto do sistema.
- **Exploração:** o uso de uma vulnerabilidade para provocar um efeito, como acessar dados sem autorização ou interromper um serviço. Testes de exploração só devem ocorrer em sistemas próprios ou com autorização explícita.

Uma vulnerabilidade não significa que o dano já aconteceu. O risco depende também de quem pode alcançar a falha, das proteções existentes e do valor dos dados ou serviços envolvidos.

## Tríade CIA

A tríade CIA reúne três objetivos importantes da segurança da informação. CIA vem dos termos em inglês *Confidentiality, Integrity, Availability*:

- **Confidencialidade:** somente pessoas autorizadas devem acessar a informação. Exemplo: proteger dados pessoais e senhas contra leitura indevida.
- **Integridade:** a informação deve permanecer correta e só pode ser alterada de forma autorizada. Exemplo: impedir que alguém mude o valor de uma transação sem permissão.
- **Disponibilidade:** sistemas e informações devem estar acessíveis quando forem necessários. Exemplo: manter cópias de segurança e recuperar um serviço após uma falha.

Um incidente pode afetar um ou mais desses objetivos. A perda de uma senha pode afetar a confidencialidade; a alteração indevida de um cadastro, a integridade; e a indisponibilidade de um site, a disponibilidade.

## Boas práticas de segurança da informação

- Conceda a cada pessoa e programa apenas as permissões necessárias para suas tarefas.
- Use senhas fortes e únicas e, quando disponível, autenticação multifator.
- Não armazene senhas em texto simples; use mecanismos próprios de hash de senha.
- Mantenha bibliotecas, sistemas e ferramentas atualizados.
- Proteja dados sensíveis em trânsito e em armazenamento, conforme a necessidade do projeto.
- Não coloque senhas, tokens ou chaves secretas no código ou em repositórios. Use meios apropriados de configuração e mantenha os segredos fora do controle de versão.
- Valide entradas e use interfaces seguras, como consultas SQL parametrizadas, para evitar que dados sejam interpretados como comandos.
- Faça cópias de segurança e teste se elas podem ser restauradas.
- Registre eventos importantes sem incluir senhas, tokens ou outros dados sensíveis nos logs.
- Teste as proteções em um ambiente controlado e com autorização.

## Exemplos no desenvolvimento de software

- **Consulta ao banco de dados:** concatenar texto digitado pela pessoa usuária em uma consulta SQL pode permitir que a entrada altere o comando. Consultas parametrizadas mantêm os valores separados da instrução.
- **Autenticação e autorização:** entrar em uma conta confirma a identidade, mas não deve dar acesso automático a todos os recursos. O programa também precisa verificar se aquela conta tem permissão para cada ação.
- **Armazenamento de senhas:** guardar a senha original no banco expõe essa senha se o arquivo ou a base de dados for acessado. Um hash de senha adequado reduz esse risco.
- **Segredos no código:** incluir uma chave de API em um arquivo versionado pode compartilhá-la com outras pessoas. Se uma chave for exposta, ela deve ser revogada e substituída.
- **Disponibilidade:** não limitar operações custosas pode consumir recursos demais e deixar o serviço lento ou indisponível. Limites, monitoramento e planejamento de recuperação ajudam a reduzir esse risco.

## Como esses conceitos ajudam na análise de vulnerabilidades

Ao analisar código, o estudante pode usar esses conceitos para organizar o raciocínio:

1. Identificar a fraqueza no código ou na configuração.
2. Entender qual ameaça poderia alcançá-la e quais condições seriam necessárias.
3. Verificar se o impacto afetaria confidencialidade, integridade, disponibilidade ou mais de um desses objetivos.
4. Avaliar a chance e o impacto no contexto, sem presumir que toda falha pode ser explorada remotamente.
5. Recomendar uma correção e pensar em testes seguros que confirmem o comportamento esperado.

A skill [Análise de vulnerabilidades](../../skills/vulnerability-analysis/SKILL.md) orienta esse processo e ajuda a apresentar os achados com evidências, impacto, severidade e formas de validação.
