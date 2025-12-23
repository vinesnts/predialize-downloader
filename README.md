# 📂 Predialize Document Downloader

Aplicação em **Python** para baixar **recursivamente todos os documentos** (PDFs e outros arquivos) da API da **Predialize**, preservando a estrutura de pastas exatamente como exibida no sistema.

Este script navega corretamente pela hierarquia de documentos utilizando o endpoint `/children`, evitando **loops infinitos** e lidando com pastas vazias ou com múltiplos níveis.

---

## 🚀 Funcionalidades

* 🌳 Navegação recursiva por pastas e subpastas
* 📥 Download automático de todos os arquivos disponíveis
* 📁 Criação da estrutura de diretórios local
* 🛡 Download seguro de arquivos grandes (streaming)
* 🔐 Autenticação via Bearer Token (configurado manualmente)

---

## 📦 Requisitos

* Python **3.8+**
* Bibliotecas Python:

  * `requests`
  * `python-dotenv`

---

## 🧪 Configuração do ambiente

### 1️⃣ Criar ambiente virtual (opcional, recomendado)

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
# ou
venv\\Scripts\\activate   # Windows
```

### 2️⃣ Instalar dependências

```bash
pip install requests python-dotenv
```

---

## 🔐 Token Bearer (obrigatório)

O token **não é gerado automaticamente** pelo script.

### Como obter o token manualmente:

1. Acesse o sistema web da Predialize:

   👉 [https://app.predialize.com.br/{contrutora}/{empreendimento}](https://app.predialize.com.br)

2. Faça login normalmente

3. Abra o **DevTools do navegador** (F12)

4. Vá até a aba **Network (Rede)**

5. Navegue pelo sistema até qualquer tela que carregue dados

6. Selecione uma requisição para `api.predialize.com.br`

7. Copie o valor do header:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

⚠️ Copie **apenas o token**, sem a palavra `Bearer`

---

## 🔧 Configuração do token no projeto

Crie um arquivo **`.env`** na raiz do projeto:

```env
PREDIALIZE_BEARER_TOKEN=SEU_TOKEN_AQUI
```

> ⚠️ Nunca versionar o arquivo `.env`

Adicione ao `.gitignore`:

```gitignore
.env
```

---

## ⚙️ Configuração da API

O endpoint base da API segue este formato:

```
https://api.predialize.com.br/company/{COMPANY}/enterprise/{ENTERPRISE}/realty/{REALTY}/document
```

### 📌 Como obter os valores `COMPANY`, `ENTERPRISE` e `REALTY`

Esses valores podem ser obtidos **diretamente pela URL do navegador** ao acessar o imóvel no sistema da Predialize.

#### Passo a passo:

1. Acesse o sistema web:

   👉 [https://app.predialize.com.br/{contrutora}/{empreendimento}](https://app.predialize.com.br)

2. Navegue até o **empreendimento / unidade** desejada

3. Observe a URL no navegador. Ela terá um formato semelhante a:

```
https://app.predialize.com.br/company/6661a3ddc7ee2a00122eb09a/enterprise/68359e86f5a1c40012c1eef9/realty/68cc283a5f813e0012b19d7a
```

4. Extraia os IDs diretamente da URL:

* **COMPANY** → `6661a3ddc7ee2a00122eb09a`
* **ENTERPRISE** → `68359e86f5a1c40012c1eef9`
* **REALTY** → `68cc283a5f813e0012b19d7a`

5. Atualize o script com esses valores:

```python
BASE_API_URL = (
    "https://api.predialize.com.br/company/COMPANY/"
    "enterprise/ENTERPRISE/"
    "realty/REALTY/"
    "document"
)
```

> ⚠️ Os IDs são específicos de cada imóvel. Para outro empreendimento ou unidade, repita o processo.

---


## ▶️ Como executar

```bash
python main.py
```

Os arquivos serão baixados automaticamente para a pasta:

```
downloads/
```

---

## 🗂 Estrutura gerada (exemplo)

```
downloads/
├── Manual do Proprietário/
│   └── Manual do Proprietário5.pdf
├── Notas Fiscais/
│   ├── 2024/
│   │   └── NF_001.pdf
│   └── 2025/
│       └── NF_002.pdf
└── Projetos/
    └── Planta.pdf
```

---

## 🧠 Como o script funciona

1. Consulta o endpoint raiz `/document`
2. Para cada pasta encontrada:

   * Baixa arquivos, se existirem
   * Consulta `/document/{id}/children` para subpastas
3. Repete o processo recursivamente
4. Mantém um controle de pastas já visitadas para evitar loops

---

## 🛑 Observações importantes

* O token Bearer pode expirar
* Se ocorrer erro `401 Unauthorized`, gere um novo token no navegador
* O script depende exclusivamente da API oficial da Predialize

---

## 📄 Licença

Uso interno / privado / pessoal.

Consulte a Predialize para regras de uso da API.

---

## 🤝 Contribuições

Pull requests são bem-vindos.

Para mudanças maiores, abra uma issue antes para discussão.
