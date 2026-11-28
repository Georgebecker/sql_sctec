# Ambiente — como subir o banco sem ser administrador

Anotado porque eu perdi tempo duas vezes com a mesma coisa. Se um dia o
`python teste_conexao.py` disser "não consegui alcançar o PostgreSQL", comece por aqui.

## O que precisa estar no ar

- **PostgreSQL 18** em `D:\Program Files\PostgreSQL\18` (binários em `bin`, dados em `data`).
- **Python 3.8+** com as dependências de `requirements.txt`.
- Variáveis de conexão no `.env` (nomes só): `DB_HOST`, `DB_PORTA`, `DB_USUARIO`,
  `DB_SENHA`, `DB_NOME`, `DB_NOME_PIPELINE`.

## Caminho 1 — o serviço do Windows (o normal)

```powershell
Start-Service postgresql-x64-18      # precisa de PowerShell como administrador
Get-Service postgresql-x64-18        # tem que mostrar Running
```

Problema: na minha sessão isso dá "não é possível abrir o serviço" — falta permissão de
administrador. Foi o que me obrigou aos caminhos 2 e 3.

## Caminho 2 — `pg_ctl` usando a pasta de dados do serviço (sem UAC)

```powershell
$bin  = 'D:\Program Files\PostgreSQL\18\bin'
$data = 'D:\Program Files\PostgreSQL\18\data'
Start-Process -FilePath "$bin\pg_ctl.exe" `
  -ArgumentList @('-D', "`"$data`"", '-l', "`"$env:TEMP\pg_service.log`"", 'start') `
  -WindowStyle Hidden
```

Funciona com o meu usuário, sem senha de administrador. Três coisas para lembrar:

1. **Sempre com `Start-Process`.** Rodar `pg_ctl start` direto no terminal trava a janela,
   porque o servidor fica dono do console. Já aconteceu.
2. **O serviço do Windows continua aparecendo "Stopped".** Não é bug: quem está rodando é
   um processo seu, não o serviço. Confira com
   `pg_ctl -D $data status`.
3. **Antes de iniciar o serviço de verdade, pare este.** Senão a porta 5432 fica ocupada e
   o `Start-Service` falha:

```powershell
& "$bin\pg_ctl.exe" -D $data -m fast stop
```

Este modo morre quando a máquina reinicia.

## Caminho 3 — cluster de teste só meu, em outra porta

Foi o que usei para testar tudo sem atrapalhar a 5432. Usa a **mesma senha do `.env`**,
para o teste ser igual ao servidor real:

```powershell
$bin  = 'D:\Program Files\PostgreSQL\18\bin'
$data = "$env:TEMP\pg_sqlsctec_5544"
if (Test-Path $data) { Remove-Item -Recurse -Force $data }

# a senha vai por arquivo temporário e não aparece na tela
$linha = Get-Content .env | Where-Object { $_ -match '^DB_SENHA=' } | Select-Object -First 1
[System.IO.File]::WriteAllText("$env:TEMP\pw.txt", $linha.Substring('DB_SENHA='.Length))

& "$bin\initdb.exe" -D $data -U postgres --pwfile="$env:TEMP\pw.txt" -A scram-sha-256 -E UTF8 --locale=C
Remove-Item "$env:TEMP\pw.txt"

Start-Process -FilePath "$bin\pg_ctl.exe" `
  -ArgumentList @('-D', "`"$data`"", '-o', '"-p 5544"', '-l', "`"$data\server.log`"", 'start') `
  -WindowStyle Hidden
```

Nos comandos do projeto, aponte a porta na hora de rodar (a variável ganha do `.env`):

```powershell
$env:DB_PORTA='5544'
python teste_conexao.py
```

Para derrubar e apagar tudo:

```powershell
& "$bin\pg_ctl.exe" -D $data -m fast stop
Remove-Item -Recurse -Force $data
```

## Armadilhas que me custaram tempo

| O que aconteceu | Por quê | O que fazer |
|---|---|---|
| `psql` ficou parado sem responder | ele pede senha na tela | use `python` com o `config.py` (lê o `.env`), ou `pgpass` |
| `pg_ctl start` travou o terminal | o servidor herda o console | `Start-Process ... -WindowStyle Hidden` |
| O `.env` tinha `DB_PORTA` duas vezes | `dotenv` usa a **última** linha | deixe uma só; para testar em outra porta, use `$env:DB_PORTA` |
| Apaguei o cluster e "sumiram" os bancos | os dados vivem na pasta do cluster | pare antes de apagar, e recrie com os scripts |
| Script rodava e não fazia nada | faltava `if __name__ == "__main__": main()` | confira o fim do arquivo depois de criar |

## Sequência completa, do zero

```powershell
python teste_conexao.py
python criar_banco.py
python criar_tabela.py
python inserir_dados.py
python verificar_dados.py
python resolver_exercicios.py          # cria a view usada na sequência
python consulta_sqlalchemy.py
python pipeline_criar_banco.py         # banco sctec_pipeline + 8 tabelas
python pipeline_dados_teste.py         # zip pequeno, para testar sem o Drive
python pipeline_extrair.py --zip data/raw/bases_teste.zip
python pipeline_transformar.py
python pipeline_analisar.py            # gráficos em saidas/pipeline/
```

Em 27/11/2026 essa sequência rodou inteira, do zero, com os 11 passos retornando 0.
