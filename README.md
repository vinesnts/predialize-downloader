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

## 🔧 Configuração via variáveis de ambiente

Toda a configuração do projeto é feita via variáveis de ambiente utilizando um arquivo `.env`.

### 📄 Arquivo `.env`

Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo:

```env
# Token Bearer obtido manualmente no navegador
PREDIALIZE_BEARER_TOKEN=SEU_TOKEN_AQUI

# IDs obtidos a partir da URL do sistema
COMPANY=company_id
ENTERPRISE=enterprise_id
REALTY=realty_id
```


## ⚙️ Configuração da API

O endpoint base da API é montado automaticamente a partir das variáveis de ambiente:

```python
BASE_API_URL = (
    f"https://api.predialize.com.br/company/{COMPANY}/"
    f"enterprise/{ENTERPRISE}/"
    f"realty/{REALTY}/"
    "document"
)
```

### 📌 Como obter `COMPANY`, `ENTERPRISE` e `REALTY`

Esses valores são extraídos diretamente da URL do navegador ao acessar o imóvel no sistema da Predialize.

#### Exemplo de URL no navegador:

```
https://app.predialize.com.br/company/66645454hg5ty4g546446/enterprise/4566564g5g45gd5tg5v/realty/464654y6yg6gdg5dg5
```

Correspondência:

* **COMPANY** → `66645454hg5ty4g546446`
* **ENTERPRISE** → `4566564g5g45gd5tg5v`
* **REALTY** → `464654y6yg6gdg5dg5`

Para outro empreendimento ou unidade, basta copiar os novos valores da URL.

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
