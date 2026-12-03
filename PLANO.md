# Plano: Da usina de cana e açúcar até você

Segunda página da série, no mesmo molde da [Colhedora de cana em 3D](https://kkyqr.itch.io/colhedora-cana) (`../colhedora-cana-web`). A colhedora cobre o **dentro da porteira**. Esta cobre o **depois da porteira**: a cana chega à usina, vira açúcar, etanol e energia elétrica e chega até você.

Título (decidido em 03/12/2026): **Da usina de cana e açúcar até você**. Título de SEO: **Da usina de cana e açúcar até você: como a cana vira açúcar, etanol e energia em 3D (depois da porteira)**.
Pasta e slug: `usina-cana-web`, `kkyqr.itch.io/usina-cana`, repositório `kayquer/usina-cana-web`.

## 1. Objetivo e público

- **Público:** estudantes de 10 a 16 anos, como na colhedora.
- **Aprendizado principal:**
  1. o que acontece dentro de uma usina, máquina por máquina;
  2. como uma tonelada de cana se divide entre açúcar, etanol, bagaço e energia, e por que a usina muda essa divisão;
  3. a cadeia depois da porteira, da balança da usina até o bolo, o tanque do carro e a tomada;
  4. os termos do agronegócio e seus autores. Na página nova, a ênfase é no depois da porteira e na agroindústria (Davis e Goldberg, 1957; Batalha, 1997; Araújo, cap. de agroindústria).
- **Ênfase visual:** modelo 3D da usina em maquete, que dá para girar, desmontar e ver por dentro.

## 2. O que reaproveitar da colhedora

| Peça | Como reaproveitar |
|---|---|
| `index.html` só com o corpo, `_teste.sh`, `ferramentas/empacotar.py` | copiar e trocar o conteúdo |
| Visualizador three.js: modos Trabalhando, Explodir e Raio-X, ficha de peças, rótulos, câmera, `explodir()` | extrair para um arquivo comum ou copiar e adaptar |
| `data/conteudo.json` (componentes, caminho, cadeia, quiz, glossário, fatos, fontes, volta) | mesmo esquema, assim o código de montagem das seções serve sem mudança |
| Modelos por script no Blender → GLB → JSON (`blender/*.py`, `glb_para_json.py`) | novos scripts, mesmo pipeline e mesma paleta |
| Painel de cabine do modo Dirigir (alavancas e mostradores SVG) | vira o painel da **sala de controle** |
| Passeio narrado, legendas, quiz com medalhas, glossário | mesma estrutura |
| Imagens (Token Plan, `wan2.7-image`) e sons e narração (ElevenLabs) | mesmo estilo de prompt; gerar poucas por vez, dentro da conversa |
| Publicação: artefato, GitHub público, itch (HTML, doação, capa clara) | mesmo roteiro |

## 3. Conteúdo: o caminho da cana na usina

Cada etapa acende as peças no 3D, como "O caminho da cana" da colhedora. Números e detalhes técnicos precisam de fonte antes de entrar na página.

| # | Etapa | Máquina no 3D | O que ensina |
|---|---|---|---|
| 1 | Chegada e pesagem | balança rodoviária e sonda de amostra | a cana é paga pelo açúcar que tem (ATR, Consecana), não só pelo peso |
| 2 | Descarga | tombador ou ponte rolante, mesa alimentadora | a usina não estoca cana: ela mói o tempo todo |
| 3 | Preparo | picador e desfibrador | abrir as células para soltar o caldo |
| 4 | Moenda | ternos de moenda com rolos e embebição | sai o caldo e sobra o bagaço (alternativa: difusor) |
| 5 | Tratamento do caldo | peneiras, aquecedor, decantador, filtro | sai a torta de filtro, que volta ao campo |
| 6 | Evaporação | evaporadores em série | o caldo vira xarope |
| 7 | Cozimento e cristalização | cozedores | nascem os cristais de açúcar |
| 8 | Centrifugação e secagem | centrífugas e secador | açúcar de um lado, mel do outro; o mel pode virar etanol |
| 9 | Fermentação | dornas com leveduras | o açúcar vira álcool; sai o vinho |
| 10 | Destilação | colunas de destilação | etanol hidratado e anidro; sobra a vinhaça, que volta ao campo |
| 11 | Caldeira e energia | caldeira a bagaço, turbina, gerador, subestação | vapor e eletricidade para a usina; a sobra vai para a rede |
| 12 | Saída | armazém e ensaque, tanques, caminhão-tanque | começa a logística até o porto, a distribuidora, o posto e o mercado |

## 4. Modelos 3D

Uma **maquete da usina em corte**, em escala de brinquedo, com prédios abertos para ver as máquinas. É feita no Blender por script, como a colhedora: low poly, sem marcas, com as mesmas cores e materiais.

- **Blocos:** recepção e moenda, fábrica de açúcar, destilaria, casa de força (caldeira, turbina e gerador), tancagem e armazém.
- **Fluxos animados** no modo Trabalhando: cana na esteira, caldo nos canos (amarelo), vapor (branco), xarope, açúcar, etanol (azul) e energia (linha pulsando até a torre). O instanced mesh e os laços de corrente da colhedora servem de base.
- **Explodir:** cada bloco sobe e se afasta; dentro de cada bloco as máquinas se separam.
- **Raio-X:** os prédios ficam transparentes e só sobram máquinas e canos. É bom para seguir o caldo.
- **Ficha de peças:** de 15 a 18 componentes, com o mesmo formato da colhedora.

## 5. Modo jogável: sala de controle

É o equivalente ao modo Dirigir. O aluno opera a usina num painel no estilo do console da colhedora.

- **Alavancas:**
  - ritmo da moagem (t/h);
  - **mix açúcar/etanol**, que reaproveita a conta do cartão "Uma tonelada de cana vira…";
  - quanto vapor vai para a turbina.
- **Mostradores:**
  - fila de caminhões no pátio;
  - nível do tanque de caldo;
  - pressão da caldeira;
  - MW exportados;
  - estoque de açúcar e de etanol.
- **Decisões:**
  - **Preços do dia:** o açúcar e o etanol mudam de preço ao longo da safra, e o aluno escolhe o mix.
  - **Cana não espera:** se a moagem for lenta, a fila cresce e a cana perde açúcar.
  - **Caldeira:** se ela ficar sem bagaço, a energia exportada cai.
- **Placar:** receita, cana perdida e energia entregue. O modelo é simplificado e serve para ensinar a tendência, como na colhedora.

## 6. Seções da página

1. Topo com o 3D, os modos e a sala de controle.
2. **Da colhedora à usina:** chamada de entrada, "a cana chegou do canavial", com link de volta para a colhedora.
3. **O caminho da cana na usina:** as 12 etapas com esquema.
4. **Da usina até você:** a cadeia depois da porteira em detalhe, com imagem, número com fonte e profissões em cada elo:
   - açúcar: armazém, porto e exportação, indústria de alimentos, mercado;
   - etanol: distribuidora, mistura na gasolina, posto, carro flex;
   - energia: subestação, rede, casa.
5. **O que volta para o campo:** bagaço, vinhaça, torta de filtro e cinzas da caldeira.
6. **De onde vêm as palavras:** a mesma caixa de autores da colhedora, com foco em agroindústria e sistemas agroindustriais.
7. Cartões no estilo da colhedora: "Safra e entressafra da usina", "Uma tonelada de cana vira…" e "Energia do bagaço".
8. Quiz de 15 perguntas, glossário, fatos e fontes. O passeio narrado percorre a usina.

## 7. Ligação entre as duas páginas

- **Na colhedora:** cada elo da coluna **Depois da porteira** (`moenda`, `acucar`, `etanol`, `energia`, `consumo`) ganha o botão **"Ver por dentro da usina"**. Ele abre a página nova na etapa certa, por exemplo `?etapa=moenda` ou `#acucar`. A página nova lê o parâmetro e abre a etapa já selecionada.
- **Na usina:** a seção 2 e o elo "Colheita" apontam de volta para a colhedora.
- **itch:**
  - descrições cruzadas;
  - uma coleção "Cana-de-açúcar em 3D" com as duas páginas;
  - devlog de lançamento na colhedora anunciando a usina.
- **GitHub:**
  - os dois READMEs se citam;
  - mesmos tópicos (`cana-de-acucar`, `agronegocio`, `cadeia-produtiva`);
  - tópico extra `usina-de-acucar` e `etanol` na nova.

## 8. SEO e GEO

Mesmo padrão aplicado à colhedora:

- **Título e metadados:**
  - título com as palavras que o público busca: usina de cana, como é feito o açúcar, como é feito o etanol, energia do bagaço, depois da porteira;
  - `meta description`, Open Graph e JSON-LD `LearningResource` com `about`, `teaches` e `citation`.
- **README:**
  - resposta direta no primeiro parágrafo;
  - perguntas frequentes ("Como o açúcar é feito na usina?", "Como a cana vira etanol?", "O que é cogeração?", "O que é depois da porteira?");
  - tabela de autores e referências em ABNT.
- **itch:**
  - título com os termos principais;
  - descrição curta com até 120 caracteres;
  - descrição em inglês e português;
  - tags: educational, sugarcane, agriculture, agribusiness, brazil, portuguese, simulation, 3d, factory, energy.

### Critérios de GEO adotados (03/12/2026)

Tirados das skills `content-aeo-optimizer` (Ryze-AI-Adgent/marketing-engineering-skills) e `geo-citability`, `geo-schema` e `geo-platform-optimizer` (zubair-trabzada/geo-seo-claude), lidas como referência:

- Resposta direta à pergunta principal nas 2 ou 3 primeiras frases, com até 60 palavras.
- Títulos H2 em forma de pergunta ("Como a cana vira açúcar?"), cada um aberto por 1 ou 2 frases de resposta.
- Passagens autocontidas de 50 a 200 palavras que nomeiam o assunto, sem "ela" ou "isso" soltos.
- Pelo menos 3 números concretos com fonte e data, e ao menos uma tabela.
- Perguntas frequentes (3 a 6) iguais às do JSON-LD `FAQPage`, quando a página as mostrar.
- Ano no título ou na abertura e `dateModified` recente.
- Termos-chave em negrito na primeira vez.
- JSON-LD `LearningResource` com `author` e `sameAs`, além de canonical e `og:url`.
- `CITATION.cff` e seção "Como citar" no README.
- Links cruzados entre a colhedora e a usina (página, README e itch).
- No itch: classificação (entradas, idioma pt-BR, legendas e tutorial, duração) e descrição curta de até 120 caracteres.
- O texto principal precisa estar no HTML inicial. Isso pesa se a página for servida fora do iframe do itch, por exemplo no GitHub Pages.

## 9. Fontes a levantar

- Processo industrial:
  - Novacana (processamento da cana);
  - Embrapa (resíduos da agroindústria canavieira);
  - apostilas de universidades (Esalq e UFSCar).
- Números do setor:
  - UNICA (moagem, mix, bioeletricidade);
  - Conab (safra 2026/27);
  - ANP (etanol e mistura obrigatória);
  - EPE ou ONS (participação do bagaço na matriz elétrica);
  - Secex (exportação de açúcar).
- Agronegócio: Davis e Goldberg (1957), Batalha (1997), Araújo (2018) e Tejon.
- Pagamento da cana: Consecana (ATR).

## 10. Etapas de trabalho

| Etapa | Entrega |
|---|---|
| E1. Roteiro e fontes | `data/conteudo.json` com etapas, componentes, cadeia, glossário e quiz; fontes conferidas |
| E2. Modelos 3D | scripts do Blender para a maquete e os blocos, exportados para JSON; conferência visual |
| E3. Página | visualizador, modos, ficha, caminho, cadeia e cartões, adaptados da colhedora |
| E4. Sala de controle | painel, modelo de fila, mix e energia; ajuste do balanceamento |
| E5. Mídia | imagens das etapas e dos elos, sons da usina (moenda, vapor, turbina), narração do passeio |
| E6. Auditorias | texto (público 10-16), UI/UX e celular, agronegócio (skills de Araújo e Batalha) |
| E7. Ligação e publicação | botões na colhedora, artefato, GitHub público, itch, coleção e devlog |

## 11. Decisões (03/12/2026)

1. **Nome:** "Da usina de cana e açúcar até você".
2. **Moenda no 3D:** sim, com ternos de moenda; o difusor só é citado no texto.
3. **Sala de controle:** entra na primeira versão (etapa E4).
4. **Logística:** ganha um mapa simples e animado: usina, porto (açúcar para exportação), distribuidora e posto (etanol), subestação e casas (energia), mercado (açúcar). Cada destino abre o elo correspondente da cadeia.
5. **Tela cheia:** botão ⛶ e tecla F na visualização 3D, como na colhedora.
