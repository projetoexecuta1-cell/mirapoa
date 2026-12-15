# MiraPOA

**A Câmara de Porto Alegre sob o olhar do cidadão.**

Portal público independente para acompanhamento da atividade da Câmara Municipal de Porto Alegre.

## Publicação

- Site: https://projetoexecuta1-cell.github.io/mirapoa/
- Painel: https://projetoexecuta1-cell.github.io/mirapoa/painel.html
- Repositório: https://github.com/projetoexecuta1-cell/mirapoa

## Estado real dos módulos

1. **Vereadores:** captura manual identificada com 39 registros da listagem oficial consultada em 15/12/2026. Atualização automática ainda falha por timeout de conexão do executor.
2. **Projetos e proposições:** amostra de 10 itens da seção “10 Projetos Mais Acessados”; não representa o universo completo e não informa a situação processual integral.
3. **Comissões:** captura manual de 12 itens visíveis na primeira página oficial em 15/12/2026; não representa o histórico completo.
4. **Votações nominais:** página e filtros implementados; base não publicada porque o executor não conseguiu acessar a fonte oficial.
5. **Presença:** página implementada; base não publicada porque a extração oficial ainda não foi validada.
6. **Despesas:** página própria implementada; não há dados financeiros individualizados publicados no MiraPOA até validação de relatório ou exportação oficial.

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

Os workflows em `.github/workflows/` executam testes e sondagens técnicas. O diagnóstico de votações e presença confirmou que o código de diagnóstico executa, mas ambas as páginas do subdomínio de votações expiraram por timeout no ambiente do GitHub Actions. O coletor de vereadores também encontrou timeout.

## Aviso institucional

O MiraPOA é uma iniciativa popular independente, sem qualquer vínculo institucional, administrativo ou político com a Câmara Municipal de Porto Alegre ou com a Prefeitura Municipal de Porto Alegre.
