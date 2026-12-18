A operação que apaga do disco os arquivos que não pertencem mais a nenhuma versão
dentro da janela de retenção é o **vacuum**. O número da decisão é a retenção:
quantas horas de histórico manter. Mantendo muito, você segura espaço; mantendo
pouco (até zero), recupera tudo agora, mas perde a viagem no tempo às versões
liberadas. Como o pedido é recuperar espaço, a retenção vai para zero.
