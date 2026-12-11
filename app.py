import streamlit as st

st.set_page_config(
    page_title="Concessão de Aposentadoria",
    page_icon="🧓",
    layout="centered",
)

st.title("🧓 Programa de Concessão de Aposentadoria")
st.write("Preencha os seus dados abaixo para verificar se já cumpre o requisito de idade.")

with st.form("form_aposentadoria"):
    nome = st.text_input("Digite o seu nome:", placeholder="Ex.: Luis P S Siqueira")
    sexo = st.radio("Selecione o seu sexo:", options=["Masculino (M)", "Feminino (F)"], horizontal=True)
    idade = st.number_input("Digite a sua idade:", min_value=0, max_value=120, value=30, step=1)
    verificar = st.form_submit_button("Verificar Aposentadoria")

if verificar:
    nome_exibicao = nome.strip() if nome.strip() else "Usuário(a)"
    idade_minima = 65 if sexo.startswith("Masculino") else 60

    if idade >= idade_minima:
        st.success(f"🎉 Parabéns, **{nome_exibicao}**! Aposentadoria concedida!!!")
        st.balloons()
    else:
        anos_restantes = idade_minima - idade
        st.warning(
            f"⏳ Que pena, **{nome_exibicao}**, ainda não foi possível conceder a sua aposentadoria. "
            f"Aguarde mais **{anos_restantes} ano(s)**."
        )
