# MiraPOA

**A Câmara de Porto Alegre sob o olhar do cidadão.**

Portal público independente para acompanhamento da atividade da Câmara Municipal de Porto Alegre.

## Publicação

- Site: https://projetoexecuta1-cell.github.io/mirapoa/
- Painel: https://projetoexecuta1-cell.github.io/mirapoa/painel.html
- Repositório: https://github.com/projetoexecuta1-cell/mirapoa

## Estado real dos módulos

1. **Vereadores:** captura manual identificada com 39 registros da listagem oficial consultada em 15/12/2026. Atualização automática ainda falha por timeout de conexão do executor.
2. **Projetos e proposições:** amostra de 10 itens da seção “10 Projetos Mais Acessados”, todos com links para os respectivos processos oficiais; não representa o universo completo.
3. **Comissões:** captura manual de 32 registros das duas primeiras páginas oficiais consultadas em 15/12/2026; quatro registros possuem link individual confirmado. Não representa o histórico completo.
4. **Votações nominais:** primeira amostra importada manualmente de CSV oficial: 35 registros individuais da votação 18983, de 09/12/2026. Não representa o conjunto das votações. A coleta automatizada segue limitada por timeout de conexão no GitHub Actions.
5. **Presença:** página e fonte oficial de assiduidade identificadas; validador de integridade e modelo mínimo documentados. Base ainda não publicada: a estrutura do relatório real precisa ser inspecionada para preservar as categorias oficiais.
6. **Despesas:** página própria e link para consulta oficial de gastos por favorecido implementados; não há dados financeiros individualizados publicados até validar a extração por gabinete e período.

## Diretrizes de dados e metodologia

- Fonte exclusiva para dados parlamentares e financeiros: Câmara Municipal de Porto Alegre e seus subdomínios institucionais.
- Não utilizar fontes externas para completar dados sem autorização expressa.
- Cada base deve identificar URL de origem, data da coleta, período coberto, método e limitações.
- Não preencher ausência de informação com zero.
- Não confundir voto contrário a emenda com voto contrário ao projeto.
- Não converter votação simbólica em votos individuais.
- Manter “Não votou”, “Justificado” e “Representação externa” distintos de “Não”.
- Não inferir presença por pronunciamento ou participação em votação.
- Não confundir pauta publicada com reunião realizada.
- Não confundir previsão orçamentária com despesa executada ou paga.
- Não expor CPF, RG, telefone privado, endereço residencial, dados bancários ou documentos pessoais.
- Preservar tipos oficiais de proposição (PLL, PLCL, PLCE, REQ, IND, PR, PELO etc.).
- Não afirmar atualização em tempo real. A frequência planejada depende de conectividade e validação das fontes.

## Execução automática

Os workflows em `.github/workflows/` executam testes e sondagens técnicas. O diagnóstico técnico foi ampliado para incluir votos, assiduidade e gastos por favorecido. As sondagens anteriores registraram timeout no ambiente do GitHub Actions; isso não prova indisponibilidade dos portais para o público. O relatório técnico é armazenado como artefato da execução.

## Aviso institucional

O MiraPOA é uma iniciativa popular independente, sem qualquer vínculo institucional, administrativo ou político com a Câmara Municipal de Porto Alegre ou com a Prefeitura Municipal de Porto Alegre.


## Importação de votações nominais por CSV

O portal oficial disponibiliza exportação CSV na página de detalhes de cada votação nominal. Para importar vários arquivos, salve-os em uma pasta com o ID no nome, por exemplo `votacao_18983.csv`, e execute:

```bash
python scripts/importar_lote_votacoes.py ./csv-votacoes --existing data/votacoes.json --collected-at 2026-12-15 --output data/votacoes.json
```

O importador valida o cabeçalho, preserva as categorias oficiais de voto, agrega os registros e interrompe a operação diante de conflito entre registros do mesmo parlamentar na mesma votação. O arquivo existente é usado como base de comparação e deduplicação. A cobertura publicada depende dos CSVs efetivamente exportados; não é uma coleta automática das 8.906 votações.
