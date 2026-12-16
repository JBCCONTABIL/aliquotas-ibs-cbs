# Alíquotas de CBS e IBS — JBC

Página única, aberta no navegador, que calcula o percentual de CBS e IBS que a empresa do Simples Nacional
informa na nota fiscal a partir de 01/2027, e gera o comunicado ao cliente (PDF, marca da JBC).

- **Usar:** dois cliques em `index.html` (Chrome ou Edge). Não instala nada, não manda nada para a internet
  (só baixa a fonte Lato do Google, se houver internet). Clientes ficam salvos no navegador; "Exportar/Importar
  clientes" passa para outro computador.
- **Editar:** mexa em `fonte.html` e rode `python3 montar.py` para gerar o `index.html` (embute a logo e o pdf.js).
- **Leitor de PDF:** pdf.js 3.11.174 da Mozilla (`vendor/`, licença Apache 2.0), embutido no arquivo.

## Regras

- % na nota = alíquota efetiva da faixa × repartição da CBS (ou do IBS) no anexo (Res. CGSN 140, arts. 59 § 4º
  e 60, redação da Res. CGSN 196/2026). Se divergir, vale o PGDAS-D.
- RBT12 = receita do mercado interno de M−13 a M−2 (LC 123, art. 18, §§ 1º, 1º-A e 15-A, redação da LC 214).
  O extrato do PGDAS-D do PA M−2 (ou posterior) fecha a base.
- Tabelas de 2027 e 2028: Anexo XVIII da LC 214 (conferidas no Planalto em 16/12/2026). 2029+ não cadastrado.
- 5ª faixa III/IV com ISS fixo; 6ª faixa sem IBS no DAS; início de atividade proporcional (art. 18, § 2º).

## Pendente

- Conferir a leitura de um extrato real (atividades, nome empresarial, RPA). Foi escrita sobre o layout do FS12.
- Comparar 2 ou 3 clientes com o cálculo manual.
