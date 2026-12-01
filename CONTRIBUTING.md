O pacote `visual.tar.xz` guarda os arquivos de tema que serão copiados para
`~/.config` e `~/.local/share`. Foi comprimido com xz para caber no limite de
25 MB por arquivo do envio pelo site do GitHub.

Fluxo de manutenção:

    # desempacotar para editar
    mkdir -p /tmp/rice-src && tar -xJf visual.tar.xz -C /tmp/rice-src

    # ... edite em /tmp/rice-src/.config e /tmp/rice-src/.local ...

    # empacotar de novo, de dentro da pasta que contém .config e .local
    tar -c --sort=name --mtime='2026-11-24 00:00:00Z' \
        --owner=0 --group=0 --numeric-owner \
        -C /tmp/rice-src .config .local | xz -6 -T0 -e > visual.tar.xz

    # atualizar os checksums usados pelo aplicador
    sha256sum visual.tar.xz visual.py aplicar-rice.sh > SHA256SUMS

Os dois wallpapers ficam em JPEG de alta qualidade para manter o pacote pequeno.
Se trocar por PNG, lembre que o arquivo cresce uns 20 MB e volta a passar do
limite de envio pelo site.

Nunca inclua credenciais, chaves SSH, históricos de navegador ou arquivos de
`~/.local/state` no pacote.
