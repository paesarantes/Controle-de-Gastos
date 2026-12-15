# 💰 Controle de Gastos

Aplicativo de linha de comando (CLI) em Python para registrar e acompanhar gastos pessoais. Simples, sem dependências externas e com os dados salvos localmente em JSON.

## ✨ Funcionalidades

- **Adicionar** gastos com descrição, valor, categoria e data
- **Listar** todos os gastos em formato de tabela, do mais recente ao mais antigo
- **Resumo por categoria** com total, porcentagem e gráfico de barras no terminal
- **Remover** gastos pelo ID
- **Persistência automática** dos dados em `gastos.json`
- Validação de entradas (valores, datas e campos vazios)
- Valores formatados no padrão brasileiro (`R$ 1.234,56`)

## 📸 Exemplo de uso

```
=============================
      CONTROLE DE GASTOS
=============================
1 - Adicionar gasto
2 - Listar gastos
3 - Resumo por categoria
4 - Remover gasto
0 - Sair
```

Resumo por categoria:

```
--- Resumo por categoria ---
Alimentação        R$ 32,50   64.4%  █████████████
Transporte         R$ 18,00   35.6%  ███████

Total geral: R$ 50,50
```

## 🚀 Como executar

**Requisitos:** Python 3.9 ou superior. Não é necessário instalar nenhuma biblioteca.

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/controle-de-gastos.git

# 2. Entre na pasta
cd controle-de-gastos

# 3. Execute o programa
python controle_gastos.py
```

Na primeira vez que você adicionar um gasto, o arquivo `gastos.json` será criado automaticamente na mesma pasta.

## 🧠 Conceitos praticados

- Funções com *type hints* e *docstrings*
- `dataclasses` para modelar os dados
- Leitura e escrita de arquivos JSON
- Tratamento de erros com `try/except`
- Validação de entrada do usuário com laços `while`
- Manipulação de datas com `datetime`
- Organização de código em um programa principal com `if __name__ == "__main__"`

## 🗂️ Estrutura do projeto

```
controle-de-gastos/
├── controle_gastos.py   # código do programa
├── gastos.json          # dados (criado automaticamente)
└── README.md
```

## 🔮 Ideias para o futuro

- Filtrar gastos por mês ou categoria
- Editar um gasto já cadastrado
- Exportar relatório para CSV
- Definir um orçamento mensal com alertas
- Testes automatizados com `pytest`

## 👤 Autor

Feito por **SEU NOME**

- GitHub: [@SEU_USUARIO](https://github.com/SEU_USUARIO)
- LinkedIn: [seu-perfil](https://www.linkedin.com/in/seu-perfil)
