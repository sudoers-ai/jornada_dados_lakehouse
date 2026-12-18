O contrato da camada limpa, aqui, é simples: `valor` maior que zero, `qtd` maior
que zero e `status` dentro do domínio conhecido (pago, cancelado, devolvido).
Toda linha que não cumpre as três regras fica de fora da silver. Cuidado para
não jogar fora pedido bom: cancelado e devolvido também são válidos.
