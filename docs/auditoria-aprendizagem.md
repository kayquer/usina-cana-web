# Auditoria de aprendizagem (05/12/2026)

Auditoria feita com a skill `aprendizagem-integrada` do repositório [kayquer/skills-aprendizagem](https://github.com/kayquer/skills-aprendizagem) (versão do commit `aab54f1`). A skill não tem um `audit.md`, então o roteiro saiu dos padrões dela:

- "Desenho de uma experiência de aprendizagem" (7 itens);
- "Escolha de tecnologia educacional" (6 perguntas);
- "Filtro de afirmações";
- a Regra transversal.

O foco é como a página ensina. Conteúdo técnico, UI e GEO já foram auditados em `auditoria.md`.

Foram lidos `index.html`, `data/conteudo.json`, `data/falas_passeio.json` e o README. Não houve teste com alunos.

## Regra transversal aplicada à página

| Pergunta da skill | Resposta para a usina |
|---|---|
| Quem aprende e quem ajuda? | Alunos de 10 a 16 anos. Quem ajuda é o professor, em aula, ou ninguém, no estudo sozinho. A página só fala com o aluno. |
| Qual é a meta? | Compreender um processo (12 etapas), reter termos (glossário e quiz) e decidir (Sala de controle). |
| Onde pode estar o obstáculo? | No **método**: muita exposição e pouca recuperação. No **adulto**: não há apoio para o professor mediar. |
| O desempenho que importa é o de agora ou o de depois? | O de depois. Hoje a página só mede o de agora: um quiz logo após a leitura, na mesma ordem das etapas. |

## Desenho da experiência: os 7 itens

| # | Item (fonte) | Situação | Nota |
|---|---|---|---|
| 1 | Significância: âncora real ou problema que importe (Bender ch03; Cosenza e Guerra ch03) | A abertura descreve a página ("Gire, desmonte e opere"), mas não faz uma pergunta. A ligação com a vida do aluno (bolo, tanque do carro, tomada) só aparece na seção da cadeia, longe do topo. | parcial |
| 2 | Atividade: o aprendiz faz ou constrói (Montessori; Anderson; Carvalho ch01) | Ponto forte. O aluno gira, desmonta, liga o Raio-X, mexe no mix e opera a usina. | bom |
| 3 | Recuperação: lembrar sem consulta e explicar (Carey ch05) | Só o quiz final, todo de reconhecimento ("o que é", "para que serve"). Não há pré-teste nem pergunta no meio do caminho. | fraco |
| 4 | Espaçamento e retorno (Carey ch04) | Não há retorno: a página não lembra o que o aluno errou nem convida a voltar outro dia. | ausente |
| 5 | Mediação: quem dá feedback, quando e por qual canal (Bender ch05; Carvalho ch09) | O feedback do quiz é imediato e explica a resposta, com o botão "Ver no modelo", e isso é bom. Para o professor não há nada: nem roteiro de aula, nem perguntas de discussão. | parcial |
| 6 | Acesso: equipamento, acessibilidade, formação de quem conduz (Fiuza e Lemos ch03, ch08) | Ponto forte. Roda no navegador e no celular e oferece várias representações (3D, planta, texto, narração com legendas). A lista de partes e as alavancas funcionam pelo teclado, e a página respeita o movimento reduzido. Falta formar quem conduz: o mesmo vazio do item 5. | bom |
| 7 | Público: publicação ou apresentação a alguém real (Bender ch03) | O aluno não produz nada que possa mostrar. A medalha some ao fechar a página. | ausente |

## Problemas encontrados, por prioridade

### Alta

**A1. A Sala de controle decide pelo aluno.** O painel mostra "Hoje rende mais: açúcar (+X%)". A mensagem do console diz "Puxe a alavanca do mix para o lado do açúcar". O aluno só obedece, e a competência "Tomar decisões", prometida na seção "O que você treina aqui", vira seguir instrução. É a substituição de que fala Montessori (fazer pelo aprendiz) e o contrário da dificuldade desejável de Carey (ch02).
*Correção sugerida:* mostrar os preços sem dizer qual rende mais. Trocar a ordem do console por uma pergunta ("O preço do etanol subiu. O que você faria com o mix?"). Retirar a ajuda aos poucos, como no padrão "Do aprendiz ao mestre": dica completa no primeiro dia de usina, pergunta no segundo e nada no terceiro. As mensagens da fila e da caldeira podem continuar, porque descrevem a consequência de uma escolha.

**A2. Três alavancas e preços mudando ao mesmo tempo, desde o primeiro segundo.** Para um aluno de 10 anos, moenda, mix e caldeira juntos, com preços que mudam a cada 30 segundos reais, é carga demais. Ninguém sabe qual escolha causou qual efeito. A skill pede ensino explícito de estratégia e prática com apoio que se retira (Cosenza e Guerra ch07; Siegel e Bryson, Estratégias 3 e 4). Carvalho ch01 lembra os princípios de carga cognitiva de Mayer.
*Correção sugerida:* abrir alavancas por fases. Dia 1: só a moenda (a fila e "cana não espera"). Dia 2: o mix. Dia 3: a caldeira. Cada fase começa com uma frase de objetivo e termina com o resultado do dia.

**A3. O turno não tem meta, fim nem reflexão.** O relógio corre sem limite e o placar só cresce. Sem um fim, não há momento de olhar para trás e transformar o fazer em conhecimento (padrão "Projeto maker", passo 5: Bender ch01; Cosenza e Guerra ch05).
*Correção sugerida:* turno com fim (um dia de usina, cerca de 12 minutos reais), seguido de um resumo: cana perdida na fila, horas sem vapor, quanto do turno o mix seguiu o melhor preço. Terminar com duas perguntas abertas: "Quando a fila cresceu, o que você fez?" e "Por que a usina não guarda cana?".

**A4. O quiz mede só o desempenho de agora, e pela posição.** As 15 perguntas vêm sempre na ordem das 12 etapas, a mesma do passeio e da seção do caminho. "Jogar de novo" repete a sequência. Todas são de reconhecimento de fato. Nenhuma pergunta sobre as decisões da Sala de controle, a cogeração na seca ou a logística, embora "Tomar decisões" e "Energia e recursos" estejam entre as competências anunciadas. Pelo filtro da skill, a medalha mede a fluência logo após ler, não a aprendizagem (Carey ch05, ch08).
*Correção sugerida:*
- sortear a ordem das perguntas e das opções;
- no "Jogar de novo", começar pelas que o aluno errou;
- trocar 4 ou 5 perguntas de "o que é" por perguntas de situação, por exemplo:
  - "A fila no pátio passou de 16 horas. O que acontece com a cana?"
  - "O etanol passou a pagar mais que o açúcar. O que a usina faz?"
  - "Por que a energia do bagaço ajuda mais em agosto que em fevereiro?"
- incluir 2 perguntas sobre a cadeia (porto, base distribuidora).

### Média

**M1. Não há pré-teste.** Errar antes de estudar melhora a retenção depois (Carey ch05).
*Correção sugerida:* três perguntas rápidas antes do passeio, sem nota ("Palpite: de onde vem a energia que a usina usa?"). Mostrar as respostas certas só no fim do passeio e retomar as mesmas três no quiz.

**M2. Não há apoio para o professor.** A skill é direta: a ferramenta não ensina sozinha. Sem objetivo, mediação e formação, ela fica na gaveta, como os tablets de Fiuza e Lemos (ch03). O README promete "aulas", mas a página não diz como usá-la numa aula.
*Correção sugerida:* um `docs/guia-do-professor.md`, com link no README e no itch, contendo:
- a questão motriz;
- um roteiro de 50 minutos;
- perguntas de discussão por seção;
- uma tarefa de produção (ver M3);
- uma revisão uma semana depois.

**M3. O aluno não produz nada nem mostra a ninguém.** A publicação é o motor da ABP (Bender ch03), e explicar a outra pessoa consolida a memória (Cosenza e Guerra ch05: *docendo discimus*).
*Correção sugerida:* no fim do turno e no fim do quiz, um "relatório do operador" em texto curto para copiar ou imprimir. Nele vão o resultado do turno, a medalha e uma frase escrita pelo aluno ("Explique a um colega por que a usina mói dia e noite").

**M4. Falta uma questão motriz no topo.** Ver o item 1 da tabela.
*Correção sugerida:* uma pergunta ao lado do título, ligada à vida do aluno. Duas opções:
- "Como o açúcar do seu bolo, o etanol do carro e a luz da sua casa saem da mesma cana?"
- "Por que o preço do etanol no posto muda, e o que a usina tem a ver com isso?"

A mesma pergunta volta no fim do quiz, para o aluno responder com as próprias palavras.

### Baixa

**B1. Não há retorno espaçado.** A página já usa `localStorage` para o som e o passeio. Ela pode guardar as perguntas erradas e, quando o aluno voltar dias depois, abrir com "Da última vez você errou 3. Quer tentar?" (Carey ch04).

**B2. O passo "Sala de controle" do passeio não abre a sala.** O passo 6 executa `modo('trab')`. A narração descreve as alavancas, mas o aluno continua vendo a usina trabalhando. Abrir a sala nesse passo e fechar no seguinte mostra o que a fala descreve.

**B3. A narração lê o texto que está na tela.** O princípio de redundância de Mayer (Carvalho ch01) diz que narrar o texto escrito pode atrapalhar. As legendas são acessibilidade e devem ficar (Fiuza e Lemos ch08). Um botão para esconder o texto do passeio resolve sem perder o recurso.

## O que já está bem e deve ficar

- O aprendiz é ativo: modos, ficha das máquinas, mix na conta de uma tonelada, Sala de controle (núcleo 6 da skill).
- Várias formas de apresentar o mesmo conteúdo: 3D, planta vista de cima, texto, mapa e narração com legendas (DUA, Fiuza e Lemos ch08).
- O feedback do quiz explica a resposta e leva ao modelo ("Ver no modelo").
- O tom é calmo e sem ameaça: "Quase.", medalhas com nomes de ofício, sem tempo no quiz. É o ambiente *allegro moderato* de Cosenza e Guerra (ch06).
- A ponte com a colhedora liga o assunto ao que veio antes.
- Os números têm fonte e data, e a página avisa que a Sala de controle é um modelo simplificado.

## Filtro de afirmações aplicado à própria página

A seção "O que você treina aqui" promete quatro competências. Pelo filtro da skill, isso hoje é crença, não resultado: nada mede essas competências dias depois, e o quiz não cobre "Tomar decisões". Isso não quer dizer que a promessa seja falsa, só que ainda não foi medida.

Para mudar isso, basta um teste pequeno com uma turma:

- o pré-teste do item M1;
- o turno com resumo;
- o mesmo questionário de situações uma semana depois.

Até lá, vale manter o aviso de `auditoria.md`: não houve teste com alunos.

## Ordem sugerida

1. A1 e A2: Sala de controle com fases e ajuda que se retira. É a maior mudança de valor, e o código da simulação já tem tudo que precisa.
2. A4 e M1: quiz sorteado, perguntas de situação e pré-teste. Mexe só em `conteudo.json` e na função `quiz()`.
3. A3 e M3: fim do turno com resumo e relatório para copiar.
4. M2 e M4: guia do professor e questão motriz. É só texto.
5. B1 a B3.

## Correções feitas (05/12/2026)

Todos os itens foram corrigidos e testados no Chrome (servidor local, tela larga e quadro de 390 px).

| Item | O que mudou |
|---|---|
| A1 | O painel não diz mais "Hoje rende mais". Ele mostra quanto 1 t de cana vale em açúcar e em etanol, e o aluno compara. A ajuda do mix vai da instrução (3 primeiras horas da fase 2) à pergunta ("qual paga mais agora?") e some na fase 3. A ajuda da moenda é instrução na fase 1 e só consequência depois; a da caldeira é instrução na fase 3 e só consequência no modo livre. |
| A2 | O turno tem 3 fases de 12 horas de usina (3 minutos reais cada). A fase 1 libera só a moenda, com o mix fixo e a caldeira automática. A fase 2 libera o mix e a fase 3, a caldeira. As alavancas presas aparecem apagadas, com cadeado e aviso no leitor de tela. Os preços sobem e descem em ondas, para o mix virar de lado pelo menos uma vez por fase. |
| A3 | Cada fase abre com objetivo e fecha com resultado e uma pergunta para pensar. O fim do turno mostra cana perdida, horas de fila, acerto do mix, falta de vapor e energia, mais duas perguntas para responder por escrito. Depois vem o modo livre, sem dicas e sem fim. |
| A4 | A ordem das perguntas e das opções é sorteada. "Jogar de novo" começa pelas erradas. Saíram 6 perguntas de "o que é" e entraram 4 de situação (moenda sobrecarregada, mix pelo preço, pilha de bagaço, energia na seca) e 2 da cadeia (porto de Santos, base distribuidora). Continuam 15 perguntas. |
| M1 | Três palpites antes de começar, uma pergunta por vez, sem nota. No quiz, a explicação lembra o que o aluno marcou no palpite. |
| M2 | `docs/guia-do-professor.md`: questão motriz, roteiro de 50 minutos, perguntas de discussão, entrega e revisão uma semana depois. O guia tem link no rodapé da página e no README. |
| M3 | Relatório do operador, com turno, quiz, perguntas erradas e respostas escritas. Ele aparece num campo de texto para copiar, porque o iframe do itch pode bloquear a área de transferência. |
| M4 | A questão motriz fica no topo e volta no fim do quiz, com campo para resposta. |
| B1 | O quiz guarda as erradas no navegador. Quem volta depois de 20 horas ou mais recebe "Bem-vindo de volta" e a opção de começar pelas erradas. |
| B2 | O passo 6 do passeio abre a Sala de controle, e o passo 7 sai dela. |
| B3 | O botão "Esconder texto" no passeio deixa só a narração. Com o som desligado, o texto sempre aparece. |

Continua valendo o limite da primeira auditoria: não houve teste com alunos.

## Problemas da skill encontrados nesta auditoria

Os problemas abaixo são da skill, não da usina. Ficam registrados para a próxima versão de `skills-aprendizagem`:

1. **Não há `audit.md`.** As skills temáticas das outras lojas trazem checklist (`skills-gamedev`, `skills-saas`, `skills-ux`). Aqui o roteiro teve de ser montado a partir de dois padrões.
2. **Não há padrão para produto digital autoexplicativo**, como jogo, simulação ou página interativa sem professor. Os padrões supõem aula ou estudo sozinho.
3. **Não há orientação sobre quiz**: ordem sorteada, perguntas de situação × de fato, onde pôr a recuperação, o que a medalha mede. Carey dá a base (ch05, ch08), mas a skill não a traduz para avaliação dentro de um produto.
4. **Falta ajuda que se retira (*fading*) em simulações.** O padrão "Do aprendiz ao mestre" fala de retirar o apoio, mas só em projetos de grupo.
5. **Os princípios de Mayer aparecem só de passagem** (Carvalho ch01). Redundância e coerência pesam em qualquer página com narração.
6. **Falta ponte com `jogos-serios-e-educacao`** (kayquer/skills-gamedev), a skill que trata de jogo educativo.

Os seis itens foram corrigidos na versão 1.1.0 da skill, de 05/12/2026: `audit.md` novo, três padrões novos, tabela de Mayer e a seção "Quando usar outra skill".
