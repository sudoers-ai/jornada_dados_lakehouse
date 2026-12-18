Por seguranca, o vacuum so roda de verdade com `dry_run=False`, e so apaga
arquivos recentes se voce desligar a trava de retencao:

    lago.dt("chamados/s1/gold").vacuum(
        retention_hours=0, enforce_retention_duration=False, dry_run=False)

Depois disso, o disco fica so com os arquivos da versao atual.
