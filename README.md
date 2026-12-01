<div align="center">

# KDE Plasma Liquid Glass Rice

**Um visual Liquid Glass para KDE Plasma 6, com instalador, backup e restauração.**

[Instalação passo a passo](docs/GUIA-DE-INSTALACAO.md) · [Créditos e licenças](CREDITS.md) · [Como contribuir](CONTRIBUTING.md)

</div>

![Prévia do desktop Liquid Glass — wallpaper 1](preview-wallpaper-1.jpg)

![Outra prévia do desktop Liquid Glass — wallpaper 2](preview-wallpaper-2.jpg)

> **Importante:** este rice altera configurações e arquivos visuais da sua sessão KDE. O instalador cria um backup antes de aplicar, mas leia o guia e confira os requisitos antes de continuar. Não execute o instalador com `sudo`.

## O que é este projeto?

Um conjunto de temas, ícones, widgets, wallpapers e configurações para transformar o KDE Plasma em um desktop inspirado em **Liquid Glass**. O conteúdo é instalado no seu usuário — principalmente em `~/.config` e `~/.local/share` — sem substituir arquivos do sistema em `/usr`.

O pacote visual está em [`visual.tar.xz`](visual.tar.xz). O script `aplicar-rice.sh` verifica os arquivos e a versão do Plasma, e então chama `visual.py` para aplicar ou restaurar o visual. Antes de alterar cada destino, o instalador guarda os arquivos anteriores em um backup dentro de `~/.local/state/rice-liquid-glass/`.

## Instalação rápida

**Recomendado:** leia primeiro o [guia completo de instalação](docs/GUIA-DE-INSTALACAO.md), especialmente a seção de backup e restauração.

1. Baixe ou clone o repositório. Se ele ainda estiver privado, sua conta precisa ter acesso:

   ```bash
   git clone https://github.com/vttorador90/kde-plasma-liquid-glass-rice.git
   cd kde-plasma-liquid-glass-rice
   ```

2. Confira o pacote e os requisitos:

   ```bash
   bash aplicar-rice.sh --verificar
   ```

3. Aplique o rice **sem instalar aplicativos**:

   ```bash
   bash aplicar-rice.sh --sem-pacotes
   ```

   Ou, se quiser que o instalador tente instalar Dolphin, Konsole e Kate caso estejam faltando:

   ```bash
   bash aplicar-rice.sh --aplicar
   ```

4. Guarde o caminho do backup impresso ao final. Depois, saia da sessão KDE e entre novamente para recarregar cursores, efeitos e aplicativos já abertos.

> O modo padrão é `--aplicar`. Para evitar instalações de pacotes, use explicitamente `--sem-pacotes`.

## Modos do instalador

| Comando | Resultado |
| --- | --- |
| `bash aplicar-rice.sh --verificar` | Verifica os checksums, o arquivo compactado e a versão do Plasma. Não aplica o rice. |
| `bash aplicar-rice.sh --sem-pacotes` | Aplica o visual sem tentar instalar Dolphin, Konsole ou Kate. |
| `bash aplicar-rice.sh --aplicar` | Aplica o visual e tenta instalar esses aplicativos caso estejam faltando. Pode pedir sua senha via `sudo` para o gerenciador de pacotes. |
| `bash aplicar-rice.sh --restaurar "CAMINHO_DO_BACKUP"` | Restaura a configuração que existia antes daquela aplicação. |
| `bash aplicar-rice.sh --help` | Mostra a ajuda do script. |

## O que vem no rice

- Temas Plasma **Vidro Liquid Rounded** e **Sumac Molten Glass**.
- Decoração de janelas Aurorae **Sumac Night Molten Glass**, com variantes.
- Esquema de cores **VidroAzul**.
- Temas de ícones **MacTahoe** e cursor **Capitaine Light**.
- Wallpapers incluídos no pacote visual.
- Widgets de relógio, calendário e timer.
- Dock **Fancy Tasks NG** e **Panel Colorizer**.
- Configurações relacionadas a Qt, GTK, Dolphin e tela de bloqueio.

Os autores e as licenças dos componentes de terceiros estão listados em [CREDITS.md](CREDITS.md). Cada componente pode ter termos próprios.

## Compatibilidade e limitações

- Feito para **KDE Plasma 6.8 ou mais recente da série 6**, conforme a verificação do script.
- Os requisitos detalhados e as limitações conhecidas estão no [guia de instalação](docs/GUIA-DE-INSTALACAO.md).
- O layout foi pensado para duas telas de 1920×1080; outras resoluções podem exigir reposicionar painéis e widgets.
- Nenhum rice consegue garantir a mesma aparência em todas as distribuições, versões, drivers, escalas ou combinações de monitores.

## Segurança, backup e reversão

- Execute como seu usuário gráfico normal, **nunca com `sudo bash aplicar-rice.sh`**.
- O modo `--aplicar` pode usar `sudo` somente para instalar Dolphin, Konsole ou Kate pelo gerenciador de pacotes do sistema. Use `--sem-pacotes` se preferir não fazer isso.
- Leia os arquivos e confira a procedência antes de executar qualquer script baixado.
- O backup cobre os arquivos que o instalador substitui. Ele **não** desfaz alterações feitas depois da aplicação, nem substitui um backup completo dos seus dados.
- Para voltar, use o caminho impresso pelo instalador. O backup fica sob `~/.local/state/rice-liquid-glass/antes-rice-*`.

## Documentação

- [Guia detalhado de instalação, aplicação e restauração](docs/GUIA-DE-INSTALACAO.md)
- [Créditos e licenças](CREDITS.md)
- [Contribuição e manutenção do pacote](CONTRIBUTING.md)
- [Licença do instalador e da documentação](LICENSE)

## Estado do repositório

O repositório permanece **privado** até que o proprietário decida torná-lo público. A publicação pública também exige revisar as licenças e os avisos dos componentes incluídos em `visual.tar.xz`.
