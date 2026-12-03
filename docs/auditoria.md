# Auditoria da página (03/12/2026)

## Testes feitos no Chrome (servidor local)

- Carregamento sem erros no console; maquete de 1,3 MB.
- Modos Trabalhando, Explodir, Raio-X dos fluxos e Sala de controle conferidos por captura.
- Sala de controle:
  - com a moenda baixa, a espera no pátio sobe;
  - com a caldeira baixa, aparece "Falta vapor";
  - os mostradores e as alavancas respondem ao teclado e ao arraste.
- Planta vista de cima e mapa de logística conferidos.
- Celular (quadro de 390 px): o botão vira "Controle", o painel mostra dois mostradores grandes e cabe na tela.
- Narração conferida por transcrição automática (passos 5 e 6), com o texto igual ao das legendas.

## Correções feitas durante a auditoria

- Peças metálicas pretas no navegador (metal sem reflexo de ambiente): brilho metálico limitado a 0,3.
- Piso e paredes opacos no Raio-X: viram vidro como as máquinas.
- Esteira e pilha de bagaço contadas como caldeira, o que inflava a caldeira na planta: renomeadas.
- "Sua casa" cortada no mapa: área do desenho aumentada.
- Enquadramento inicial muito aberto: câmera mais próxima.

## Conteúdo

- Números conferidos em fontes abertas (ver `pesquisa-fontes.md`).
- Itens sem fonte aberta ficaram sem número.
- A mistura obrigatória E32 (desde 1º/8/2026) substituiu o E30 também na página da colhedora.
- Critérios de GEO aplicados:
  - títulos em pergunta com resposta direta;
  - números com fonte e data;
  - tabela no README;
  - JSON-LD `LearningResource` com autor e `sameAs`;
  - canonical, `CITATION.cff` e "Como citar".

## Limites

- Não houve teste com alunos nem em celular de verdade.
- A Sala de controle é um modelo simplificado com preços de mentirinha.
- Parte dos valores típicos do processo vem de um texto da Embrapa de 2012 sobre sorgo sacarino que segue o mesmo processo da cana.
