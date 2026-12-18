Por segurança, o vacuum só roda de verdade com `dry_run=False`, e só apaga
arquivos recentes se você desligar a trava de retenção:

    lago.dt("chamados/s1/gold").vacuum(
        retention_hours=0, enforce_retention_duration=False, dry_run=False)

Depois disso, o disco fica só com os arquivos da versão atual.
