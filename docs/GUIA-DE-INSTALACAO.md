# Guia de instalação — KDE Plasma Liquid Glass Rice

Este guia explica como conferir os arquivos, aplicar o visual e voltar à configuração anterior. Leia tudo antes de começar; não é necessário ter experiência com Linux para seguir os passos.

## 1. Antes de começar

### Requisitos

Você precisa de:

- Uma sessão gráfica do **KDE Plasma 6.8 ou mais recente da série 6**.
- `bash`, `python3`, `tar`, `xz` e `sha256sum`.
- `qdbus6` ou `qdbus-qt6`, usado para identificar a atividade atual do Plasma.
- `systemctl --user` funcionando na sessão, para parar e iniciar o Plasma Shell durante a aplicação.
- Conexão com a internet se for clonar o repositório ou instalar aplicativos ausentes.

O instalador também pode usar `xdg-user-dir` para criar atalhos para suas pastas pessoais. Se o comando não estiver instalado ou configurado, essa parte é simplesmente ignorada.

### Confira sua versão do Plasma

Abra **Configurações do Sistema → Sobre este sistema** e confira a versão do Plasma. O próprio comando de verificação também informa a versão e interrompe a execução se ela não corresponder ao requisito.

> Se o seu sistema não tem KDE Plasma, está em uma versão incompatível ou você está fora de uma sessão gráfica do Plasma, não continue.

### Faça um backup pessoal

O instalador cria um backup dos destinos que ele substituir, mas é prudente guardar também seus arquivos importantes. Um backup do rice não é um backup completo do computador e não protege contra falha de disco ou outros problemas.

## 2. Baixe os arquivos

### Opção A — Git

Se você tem Git instalado e acesso ao repositório:

```bash
git clone https://github.com/vttorador90/kde-plasma-liquid-glass-rice.git
cd kde-plasma-liquid-glass-rice
```

Se o repositório ainda estiver privado, apenas contas autorizadas conseguirão cloná-lo. Quando ele estiver público, o mesmo endereço poderá ser usado por qualquer pessoa.

### Opção B — baixar pelo GitHub

Na página do repositório, use **Code → Download ZIP** e extraia o ZIP. Abra o terminal dentro da pasta extraída. O diretório precisa conter juntos `aplicar-rice.sh`, `visual.py`, `visual.tar.xz` e `SHA256SUMS`.

Não extraia `visual.tar.xz` manualmente para instalar. O script lê esse arquivo automaticamente.

## 3. Verifique antes de aplicar

No terminal, já dentro da pasta do projeto, execute:

```bash
bash aplicar-rice.sh --verificar
```

Esse modo confere os checksums, testa o arquivo `visual.tar.xz` e verifica a versão do Plasma. Ele **não aplica** o tema nem altera seu desktop.

Se aparecer erro de checksum, arquivo ausente ou versão incompatível, pare aqui. Não ignore o erro: confirme que baixou todos os arquivos da mesma revisão do repositório e tente novamente.

## 4. Escolha como instalar

### Recomendado: aplicar sem instalar aplicativos

Para não permitir que o script instale programas, rode:

```bash
bash aplicar-rice.sh --sem-pacotes
```

Você poderá instalar Dolphin, Konsole ou Kate depois, se precisar. O script não pede para executar o instalador inteiro como administrador.

### Aplicar e permitir instalação dos aplicativos opcionais

Se quiser que o script tente instalar Dolphin, Konsole e Kate quando não estiverem disponíveis, rode:

```bash
bash aplicar-rice.sh --aplicar
```

A instalação depende do gerenciador de pacotes reconhecido no seu sistema (`pacman`, `apt-get`, `dnf` ou `zypper`). Se for necessário, o comando `sudo` pedirá autorização para instalar os aplicativos. Leia a solicitação e confirme somente se concordar. Se a instalação falhar, o script informa que continuará com a parte visual.

> Não use `sudo` antes de `bash aplicar-rice.sh`. A aplicação do rice deve ser executada no usuário que está conectado à sessão KDE.

## 5. O que acontece durante a aplicação

Em linhas gerais, o instalador:

1. Confere a versão do Plasma e os arquivos do pacote.
2. Obtém o identificador da atividade atual do Plasma.
3. Extrai temporariamente os arquivos de tema em uma pasta de trabalho do usuário.
4. Ajusta os caminhos específicos do usuário quando há marcadores no pacote.
5. Cria o backup dos destinos que já existem.
6. Para temporariamente o Plasma Shell, copia os arquivos do rice para os destinos do usuário e inicia o Plasma Shell novamente.
7. Informa onde o backup foi salvo.

A aplicação grava principalmente em `~/.config` e `~/.local/share`. Ela não deve ser executada com privilégios de root.

## 6. Depois da aplicação

Quando o script terminar:

1. Anote ou copie o caminho que começa com algo como:
   `~/.local/state/rice-liquid-glass/antes-rice-...`
2. Salve seu trabalho em todos os aplicativos.
3. Saia da sessão KDE e entre novamente. Isso ajuda a recarregar cursores, efeitos e aplicativos que já estavam abertos.
4. Confira painéis, dock, widgets, escala e posição dos monitores.

O layout foi feito para duas telas 1920×1080. Em outras resoluções, abra o modo de edição do Plasma e ajuste os painéis e widgets conforme necessário.

## 7. Como restaurar o visual anterior

Use o caminho exato impresso na aplicação. Exemplo — substitua o caminho de exemplo pelo seu:

```bash
bash aplicar-rice.sh --restaurar "$HOME/.local/state/rice-liquid-glass/antes-rice-COLE-O-SUFIXO-AQUI"
```

Você também pode listar os backups disponíveis:

```bash
ls -1dt "$HOME"/.local/state/rice-liquid-glass/antes-rice-*
```

Copie o caminho desejado e passe-o ao comando de restauração, por exemplo:

```bash
bash aplicar-rice.sh --restaurar "/home/seu-usuario/.local/state/rice-liquid-glass/antes-rice-20261201-000000"
```

O comando de restauração só aceita um backup criado pelo instalador dentro do diretório de estado do rice. Após restaurar, saia e entre novamente na sessão para recarregar os aplicativos e efeitos.

> A restauração devolve os arquivos salvos antes daquela aplicação. Ela não apaga alterações feitas manualmente depois da instalação; veja o aviso final para entender esse limite.

## 8. Problemas comuns

### `sha256sum` informa que um arquivo falhou

Baixe novamente os arquivos completos do mesmo commit. Não edite `visual.py`, `aplicar-rice.sh` ou `visual.tar.xz` antes de executar a verificação; qualquer alteração muda o checksum. Não apague a linha que falhou para contornar o problema.

### O script informa que o Plasma não é compatível

Confirme a versão em Configurações do Sistema. O pacote requer Plasma 6.8 ou mais recente da série 6. Não force a aplicação em versões diferentes: layout e widgets podem depender de recursos específicos.

### O script não encontra `qdbus6` ou `qdbus-qt6`

Confira se os componentes de desenvolvimento/execução Qt e KDE que fornecem o QDBus estão instalados na sua distribuição. O script precisa desse utilitário para consultar a sessão.

### O Plasma Shell não reinicia ou `systemctl --user` falha

Confirme que o terminal foi aberto dentro da sessão gráfica KDE com o usuário correto. Não rode o comando via `sudo`, SSH sem sessão gráfica ou como outro usuário.

### Faltam ícones, widgets ou temas

Confira se a verificação passou e se o pacote foi extraído sem erro. Alguns widgets ou efeitos podem exigir componentes disponíveis apenas em determinadas versões/distribuições do KDE. Saia e entre novamente na sessão antes de reaplicar.

### O painel parece opaco

Confira se o efeito de desfoque/blur está disponível e ativo nas configurações de efeitos do Plasma. O resultado depende do compositor, driver gráfico e configuração da sessão.

### Atalhos de pastas não aparecem

A criação de atalhos depende de `xdg-user-dir`, da configuração das pastas XDG e de uma pasta Desktop existente. Se esses requisitos não estiverem presentes, a aplicação visual continua sem esses atalhos.

## 9. Privacidade e limites do backup

- O instalador trabalha no usuário atual. Não execute com `sudo`.
- O modo `--aplicar` pode solicitar autorização apenas para instalar os aplicativos listados; `--sem-pacotes` evita essa tentativa.
- O backup é criado em `~/.local/state/rice-liquid-glass/`. Ele contém cópias dos arquivos que foram substituídos e pode revelar suas preferências pessoais. Não o publique nem o envie a terceiros.
- O backup não inclui necessariamente todo arquivo que o Plasma ou outros programas possam modificar durante o uso do desktop.
- Restaurar o backup não desfaz alterações feitas depois da instalação nos mesmos arquivos; essas alterações podem ser guardadas em uma pasta temporária `apos-rice-*` no diretório de estado.

## 10. Checklist antes de pedir ajuda

Ao relatar um problema, informe:

- Sua distribuição Linux e versão.
- A versão do KDE Plasma e se a sessão é Wayland ou X11.
- Qual comando executou (`--verificar`, `--sem-pacotes`, `--aplicar` ou `--restaurar`).
- A mensagem de erro completa, removendo informações pessoais se houver.

Nunca envie seu backup, arquivos de configuração pessoais, tokens, senhas, chaves SSH ou dados privados para pedir suporte.
