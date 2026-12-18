O contrato da camada limpa, aqui, e simples: `valor` maior que zero, `qtd` maior
que zero e `status` dentro do dominio conhecido (pago, cancelado, devolvido).
Toda linha que nao cumpre as tres regras fica de fora da silver. Cuidado para
nao jogar fora pedido bom: cancelado e devolvido tambem sao validos.
