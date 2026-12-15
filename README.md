# MiraPOA

**A Câmara de Porto Alegre sob o olhar do cidadão.**

Portal público independente para acompanhamento da atividade da Câmara Municipal de Porto Alegre.

## Estado do projeto

Versão inicial responsiva publicada, com páginas de consulta para vereadores, votações, proposições, presença e comissões. A base inicial de vereadores é uma captura manual identificada da listagem oficial. A coleta automática ainda enfrenta timeout de conexão com o domínio da Câmara. As demais bases não serão preenchidas até validação da extração oficial.

## Diretrizes

- Interface responsiva para computador, tablet e celular.
- Identidade visual em azul-claro, azul institucional e branco.
- Consulta pública sem cadastro.
- Atualização planejada a cada 6 horas, condicionada à disponibilidade das fontes.
- Indicação de fonte, período e data da coleta.
- Não coletar nem publicar CPF, RG, documentos, telefones privados, endereços residenciais ou dados pessoais desnecessários.
- Preservar histórico de mandatos, titulares e suplentes com seus períodos de exercício.
- Distinguir projetos, indicações, requerimentos, emendas e tipos de votação.
- Não inferir que uma solicitação foi atendida apenas porque foi protocolada.

## Módulos planejados

1. Vereadores — página de consulta e captura inicial publicada; atualização automática pendente.
2. Projetos e proposições — página de consulta criada; integração pendente.
3. Votações nominais — página de consulta criada; integração pendente.
4. Presença nas sessões — página de consulta criada; integração pendente.
5. Despesas e gastos de gabinete — fonte em investigação.
6. Comissões e reuniões — página de consulta criada; integração pendente.

## Fontes

Fonte exclusiva para dados: Câmara Municipal de Porto Alegre e subdomínios institucionais. Nenhum dado externo será incorporado sem autorização expressa. Cada módulo deverá documentar a fonte e as limitações dos dados. A disponibilidade de uma API ou arquivo será testada antes de automatizar a coleta.

## Aviso institucional

O MiraPOA é uma iniciativa popular independente, sem qualquer vínculo institucional, administrativo ou político com a Câmara Municipal de Porto Alegre ou com a Prefeitura Municipal de Porto Alegre.
