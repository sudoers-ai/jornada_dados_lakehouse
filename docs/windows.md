# 🪟 Windows: preparar com WSL2

> ⬅️ [README principal](../README.md)

Este repositório roda em Docker. No Windows, o caminho é o **WSL2** (o Linux que roda
dentro do Windows). É o mesmo ambiente dos outros repositórios da Jornada.

## 1. Instalar o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Isso instala o Ubuntu.

## 2. Docker Desktop

Baixe o **Docker Desktop** e, em **Settings → Resources → WSL integration**, ligue a
integração com o Ubuntu. Deixe o Docker Desktop **aberto** sempre que for usar o repositório.

## 3. Trabalhe DENTRO do WSL

Abra o **Ubuntu** (menu Iniciar) e clone o repositório **dentro do Linux**, não no `C:`:

```bash
cd ~
git clone <endereço-do-repositório> jornada_dados_lakehouse
cd jornada_dados_lakehouse
make verificar
make subir
```

> ⚠️ Não coloque o projeto em `/mnt/c/...` (o disco do Windows): fica muito lento e dá
> problema de permissão. Use a pasta do Linux (`~/`).

## 4. Abrir o JupyterLab

`make subir` mostra o endereço (algo como `http://localhost:9343`). Abra no navegador do
Windows normalmente.

## Se travar

- `make verificar` diz se o Docker respondeu e se as portas estão livres.
- Pouca memória? No arquivo `.wslconfig` (na sua pasta de usuário do Windows), reserve mais
  memória para o WSL. O laboratório cabe em 8 GB.
- Mais tropeços em [docs/faq.md](faq.md).
