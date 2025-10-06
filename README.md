# TRT-18 Jurisprudence API

Este projeto fornece um protótipo de API FastAPI para extração de jurisprudência do Tribunal Regional do Trabalho da 18ª Região.

## Pré-requisitos

- Python 3.10 ou superior instalado.
- `pip` atualizado.
- Recomendado: ambiente virtual dedicado (venv).

## Preparação do ambiente

### 1. Verificar a instalação do Python e do `pip`

No Windows, abra um **PowerShell** e execute:

```powershell
python --version
pip --version
```

Se algum comando retornar erro de "arquivo não encontrado", significa que o Python não está instalado corretamente ou o diretório não está no `PATH`.

### 2. Reinstalar ou reparar o Python (caso necessário)

1. Baixe o instalador oficial do Python em <https://www.python.org/downloads/windows/>.
2. Ao executar o instalador, marque as opções **"Add Python to PATH"** e **"Install for all users"**.
3. Escolha a opção **"Repair"** se o Python já estiver instalado ou conclua a instalação completa.

Após concluir, feche e reabra o PowerShell e repita os comandos do passo anterior para confirmar se o Python e o `pip` estão acessíveis.

### 3. Utilizar `python -m pip`

Algumas instalações do Windows possuem múltiplas versões do Python. Para garantir que o `pip` utilizado é o da versão correta, prefira o comando:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se o comando `python` ainda não for reconhecido, experimente utilizar o **launcher** do Windows:

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

### 4. Criar um ambiente virtual (opcional, mas recomendado)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Caso o PowerShell bloqueie a ativação, execute-o como administrador e rode:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Executando a API localmente

Após instalar as dependências, execute o servidor de desenvolvimento:

```powershell
uvicorn main:app --reload
```

A API ficará disponível em <http://127.0.0.1:8000>. A documentação interativa pode ser acessada em <http://127.0.0.1:8000/docs>.

## Testando a rota de extração

Envie uma requisição `POST` para `/extract-jurisprudence` com um JSON no formato:

```json
{
  "caseDetails": "Descrição do caso",
  "jurisprudenceScope": "Trabalhista",
  "citationFormat": "summary"
}
```

A resposta conterá uma lista de jurisprudências de exemplo.

## Solução de problemas comuns

- **Fatal error in launcher**: geralmente indica que o executável do Python referenciado pelo `pip` foi movido ou removido. Reinstale ou repare o Python conforme descrito acima.
- **Permissões no PowerShell**: utilize `Set-ExecutionPolicy` para permitir a ativação de ambientes virtuais.
- **Porta ocupada ao rodar o uvicorn**: escolha outra porta com `uvicorn main:app --reload --port 8001`.

## Licença

Este repositório é apenas um protótipo educacional. Adapte conforme necessário para uso real.
