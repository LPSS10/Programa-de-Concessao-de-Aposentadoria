# 🧓 Programa de Concessão de Aposentadoria

Programa desenvolvido em **Python** para avaliar a concessão de aposentadoria com base no sexo e na idade informados pelo usuário, disponível tanto para execução em linha de comando quanto em aplicação web interativa via **Streamlit**.

[![Acessar Demonstração Online](https://img.shields.io/badge/Streamlit-Acessar%20Demonstração%20Online-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://programa-de-concessao-de-aposentadoria-2ra2fjp3qpahnhfxvmygyv.streamlit.app/)

---

## 🖼️ Demonstração da Aplicação

![Demonstração do programa de concessão de aposentadoria](assets/tela.png)

---

## 📋 Regras Aplicadas no Sistema

* **Sexo Masculino (`M`):** Aposentadoria concedida a partir de **65 anos**.
* **Sexo Feminino (`F`):** Aposentadoria concedida a partir de **60 anos**.
* Caso a idade esteja abaixo do limite, o programa informa quantos anos faltam para atingir o requisito.

---

## 🗂️ Estrutura do Projeto

```text
Programa-de-Concessao-de-Aposentadoria/
├── assets/
│   └── tela.png
├── app.py
├── programa_de_concessao_de_aposentadoria.py
├── .gitignore
└── README.md
```

---

## 🚀 Como Executar Localmente

1. Clone o repositório e acesse a pasta:
   ```bash
   git clone https://github.com/LPSS10/Programa-de-Concessao-de-Aposentadoria.git
   cd Programa-de-Concessao-de-Aposentadoria
   ```
2. **Versão de linha de comando (terminal):**
   ```powershell
   python .\programa_de_concessao_de_aposentadoria.py
   ```
3. **Versão web com Streamlit:**
   ```powershell
   streamlit run .\app.py
   ```

---

## 💡 Exemplo de Uso (Terminal)

```text
Programa para avaliação de concessão de aposentadoria
Para verificar preencha os seus dados:
Digite o seu nome: Luis P S Siqueira
Digite o seu sexo (M ou F): M
Digite a sua idade: 45
Que pena Luis P S Siqueira, ainda não foi possível conceder a sua aposentadoria, aguarde mais 20 anos.
```