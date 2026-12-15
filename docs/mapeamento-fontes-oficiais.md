# Mapeamento das fontes oficiais — MiraPOA

**Escopo:** somente conteúdo público disponibilizado pela Câmara Municipal de Porto Alegre em `camarapoa.rs.gov.br` e seus subdomínios institucionais. Links para domínios externos não serão usados como fontes de dados sem autorização expressa.

**Levantamento inicial:** 14/12/2026. Este documento registra o que foi observado na navegação; não significa que a extração automatizada já esteja validada.

## Inventário por módulo

| Módulo MiraPOA | Fonte oficial identificada | Dados observados | Situação técnica |
|---|---|---|---|
| Vereadores | https://www.camarapoa.rs.gov.br/vereadores | Relação de parlamentares, partido, indicação de substituição e seção de licenciados; perfis individuais | Página acessível. Validar campos e histórico de mandato antes de armazenar |
| Perfil parlamentar | https://www.camarapoa.rs.gov.br/vereadores/aldacir-oliboni (exemplo) | Nome, partido, biografia, fotografia, projetos associados e notícias | Página acessível. Excluir e-mail e telefones do conjunto de dados do MiraPOA |
| Projetos | https://www.camarapoa.rs.gov.br/projetos | Busca por número/ano/autor/palavra-chave, tipo, autor, situação; listagem com processo, ementa, autoria e última tramitação | Página acessível. Necessário testar paginação, filtros e detalhes do processo |
| Detalhe de processo | https://www.camarapoa.rs.gov.br/processos/141242 (exemplo) | Rota oficial de detalhe do processo legislativo | Rota identificada; campos ainda não validados nesta leitura |
| Votações | https://votacoes.camarapoa.rs.gov.br/votacoes | Lista de votações, data, proposição, sim/não/abstenções e resultado; filtros Todas/Nominais/Simbólicas | Página acessível. O portal informa que não atualiza em tempo real; conferir atualidade de cada registro |
| Detalhe de votação | https://votacoes.camarapoa.rs.gov.br/votacoes/18989 (exemplo) | Rota de detalhe individual da votação | Rota identificada; validar lista nominal de votos e vínculo com processo |
| Sessões plenárias | https://www.camarapoa.rs.gov.br/sessoes_plenarias | Sessões realizadas, data, tipo, legislatura, documentos, ordem do dia, registros de pronunciamentos e link para votações | Página acessível; 3.147 registros exibidos na consulta observada |
| Reuniões de comissões | https://www.camarapoa.rs.gov.br/reunioes_de_comissoes | Data, título, pauta/descrição, proponente, reuniões futuras e realizadas | Página acessível; 4.638 registros exibidos na consulta observada |
| Despesas / transparência | https://transparencia.camarapoa.rs.gov.br/ | Portal Transparência vinculado pela página principal | O navegador de pesquisa retornou apenas estrutura parcial/área dinâmica. Categorias, filtros e arquivos ainda precisam ser identificados |
| Legislação | https://www.camarapoa.rs.gov.br/legislativo/legislacao | Página institucional de legislação; também há documentos PDF oficiais | Rota identificada; inventariar normas e metadados se necessário |
| Comissões / composição | Página de reuniões e páginas institucionais de comissões | Reuniões, pautas, proponentes e documentos/atas | Reuniões confirmadas; composição atual e histórico de integrantes ainda não mapeados |

## Canais e URLs oficiais adicionais observados

- Portal principal: https://www.camarapoa.rs.gov.br/
- Agenda institucional: https://agenda.camarapoa.rs.gov.br/ — subdomínio oficial vinculado pelo portal; utilizar somente após confirmar quais registros são pertinentes à atividade parlamentar.
- Votações: https://votacoes.camarapoa.rs.gov.br/
- Transparência: https://transparencia.camarapoa.rs.gov.br/
- Arquivos institucionais: links PDF em `camarapoa.rs.gov.br/draco/` e `camarapoa.rs.gov.br/site/`.

## API de vereadores — pendência de validação

Foi anteriormente identificado o endereço `https://portal-api.camarapoa.rs.gov.br/v1/vereadores.json` como possível endpoint oficial. A ferramenta de navegação não conseguiu abri-lo nesta verificação. O repositório contém um script de diagnóstico que consulta esse endereço sem imprimir valores de registros. Portanto, **não considerar a API validada nem consumir o JSON integral** até confirmar resposta, estrutura e campos.

Se a API responder, a extração deverá aplicar allowlist de campos públicos necessários (por exemplo: nome parlamentar, partido e situação/mandato, se esses campos existirem). Não armazenar CPF, e-mail, telefone, matrícula ou outros identificadores/contatos pessoais.

## Regras de qualidade e publicação

1. Registrar URL de origem, data/hora da coleta, período de referência e método de extração.
2. Preservar o identificador oficial do processo/votação/sessão quando disponível.
3. Distinguir projeto de lei, requerimento, indicação, moção, emenda e outros tipos de proposição.
4. Distinguir ausência de dado de valor zero; usar “não publicado”, “não localizado” ou “indisponível”.
5. Respeitar o período efetivo de exercício do titular e do suplente; não atribuir atividades fora do mandato.
6. Não inferir presença a partir de pronunciamento, nem execução de serviço a partir de pedido protocolado.
7. Não publicar dados pessoais desnecessários; filtrar no coletor antes de persistir os dados.
8. Não chamar a coleta de tempo real se a fonte não garantir atualização em tempo real.

## Próximas verificações técnicas

1. Abrir perfis de diferentes vereadores e comparar campos; identificar como o site indica titulares, suplentes, substituições e licenças.
2. Testar detalhes de processo e votação; localizar votos nominais, documentos e datas.
3. Mapear a estrutura do Portal Transparência manualmente e identificar relatórios/exportações oficiais de despesas.
4. Identificar páginas de composição das comissões e eventuais atas/relatórios.
5. Executar o script de diagnóstico da API de vereadores e revisar os logs do GitHub Actions.
6. Implementar primeiro a coleta sanitizada de vereadores; depois avançar módulo a módulo.

## Limitações deste levantamento

As páginas dinâmicas podem carregar dados por JavaScript e não expor toda a estrutura na visualização textual. A existência de uma página ou rota não prova que haja API pública estável. Cada fonte deve ser validada por teste automatizado antes de ser integrada.
