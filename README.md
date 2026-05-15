# 🖥️ GeradorRelatorioNotas

Uma aplicacao desktop simples em **Python + Tkinter** para gerar **relatorios de notas de compra em Excel** a partir de um intervalo de datas e dados de um banco **Firebird SQL**.

> ⚠️ Este repositorio foi preparado para portfolio.  
> Credenciais, caminhos internos e planilhas reais nao estao incluidos.

---

## 🚀 O que a aplicacao faz

- 📅 Permite selecionar data inicial e final em interface grafica
- 🔎 Consulta notas de compra no banco
- 🧾 Filtra notas validas conforme regras do processo
- 📊 Gera relatorio em Excel
- 🧮 Exporta totais como ICMS, IPI, produtos e valor da nota
- 🐾 Possui versao para base pet
- 🏪 Possui versao para base principal/bazar

---

## 🛠️ Tecnologias

- **Python 3**
- **Tkinter**
- **tkcalendar**
- **Firebird SQL / fdb**
- **openpyxl**
- **python-dotenv**

---

## ⚙️ Como foi construido

- Interface desktop com campos de data e botao de geracao
- Consulta parametrizada por intervalo de datas
- Exportacao automatica para planilha `.xlsx`
- Separacao entre versao principal e versao pet
- Credenciais movidas para variaveis de ambiente

---

## 🔐 Observação sobre execução

Este projeto depende de configurações privadas, como tokens, credenciais, banco de dados, arquivos locais ou integrações da operação real.

Por segurança, esses dados não foram incluídos no repositório. O objetivo aqui é demonstrar a arquitetura, as tecnologias utilizadas e as soluções implementadas.

---

## ✨ Aprendizados do projeto

- Criacao de interface desktop com Tkinter
- Geracao de relatorios Excel por periodo
- Integracao de uma aplicacao local com banco SQL
- Uso de formularios simples para reduzir tarefas manuais
- Separacao de credenciais do codigo

---

## 👨‍💻 Autor

Desenvolvido por **Mateus Bastos**  
🔗 [LinkedIn](https://www.linkedin.com/in/mateus-bastos-825572139/) | [GitHub](https://github.com/teusbastos)
