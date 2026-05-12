import streamlit as st

st.set_page_config(page_title="Vorsten van Catan – MVP Planner", layout="wide")

st.title("🏰 Vorsten van Catan (2 spelers) – Digitale versie")
st.caption("Projectoverzicht en MVP-planning")

col1, col2, col3 = st.columns(3)
col1.metric("Winconditie", "7 VP")
col2.metric("AI niveaus", "3")
col3.metric("Draw stacks", "4 + 1 discard")

st.markdown("---")

st.subheader("🎯 Productdoel")
st.write(
    "Een digitale versie die het fysieke kaartspel nauwkeurig benadert, "
    "met hotseat en AI op één toestel."
)

st.subheader("🔄 Turn flow")
turn_flow = [
    "🎲 Rol productie + trek event",
    "🌾 Verwerk productie en modifiers",
    "⚡ Voer acties uit (bouwen, spelen, traden, interactie)",
    "🖐️ Hand management",
    "🔁 Optionele kaartwissel",
]
for idx, step in enumerate(turn_flow, start=1):
    st.write(f"{idx}. {step}")

st.subheader("🤖 AI roadmap")
with st.expander("Easy"):
    st.write("Random keuzes, minimale evaluatie.")
with st.expander("Medium"):
    st.write("Prioriteit: stad > nederzetting > kaarten.")
with st.expander("Hard"):
    st.write("Optimalisatie op VP/progress + trade bij resource lock.")

st.subheader("📦 MVP checklist")
st.checkbox("Basisregels volledig", value=False)
st.checkbox("Alle basiskaarten geïmplementeerd", value=False)
st.checkbox("AI 3 niveaus stabiel", value=False)
st.checkbox("Duidelijke desktop/tablet UI", value=False)

st.info(
    "Deze Streamlit-pagina is een projectdashboard. "
    "De uiteindelijke volledige game-loop wordt in de game-engine gebouwd."
)
