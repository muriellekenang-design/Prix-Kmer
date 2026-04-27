import streamlit as st
import pandas as pd
import os

def add_bg_from_url():
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-image: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)),  url("https://images.unsplash.com/photo-1542838132-92c53300491e?q=80&w=2000");
                background-attachment: fixed;
                background-size: cover;
            }}
            
            .stMarkdown, .stTitle, .stHeader, .stMetric {{
                background-color: rgba(0, 0, 0, 0.7);
                color: white;
                padding: 20px;
                border-radius: 15px;
            }}
            </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_url()
# Configuration simple
st.set_page_config(page_title="Prix-Kmer Tracker", page_icon="🛒")

DATA_FILE = "prix_marches.csv"

# Fonction pour charger les données
def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Date", "Produit", "Marché", "Prix_FCFA"])

# --- INTERFACE ---
st.title("🛒 Prix-Kmer : Observatoire des Marchés")
st.write("Collecte collaborative des prix des produits de première nécessité.")

# Section Collecte
with st.expander("➕ Enregistrer un nouveau prix", expanded=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        produit = st.selectbox("Produit", ["Riz (50kg)", "Huile (1L)", "Gaz (12.5kg)", "Sucre (1kg)", "Sac de Sel"])
    with col2:
        marche = st.selectbox("Marché", ["Mfoundi", "Mokolo", "Étouidi", "Sandaga", "Central"])
    with col3:
        prix = st.number_input("Prix constaté (FCFA)", min_value=0, step=25)
    
    if st.button("Valider l'enregistrement"):
        new_data = pd.DataFrame([[pd.Timestamp.now().strftime("%Y-%m-%d"), produit, marche, prix]], 
                                columns=["Date", "Produit", "Marché", "Prix_FCFA"])
        df = load_data()
        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        st.success("Donnée enregistrée avec succès !")

# Section Analyse Descriptive
st.divider()
df = load_data()

if not df.empty:
    st.subheader("📊 Analyse Descriptive des Prix")
    
    # 1. Résumé statistique simple
    selected_prod = st.selectbox("Choisir un produit pour voir les stats", df["Produit"].unique())
    sub_df = df[df["Produit"] == selected_prod]
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Prix Moyen", f"{int(sub_df['Prix_FCFA'].mean())} FCFA")
    c2.metric("Prix Minimum", f"{sub_df['Prix_FCFA'].min()} FCFA")
    c3.metric("Prix Maximum", f"{sub_df['Prix_FCFA'].max()} FCFA")

    # 2. Comparaison visuelle simple
    st.write(f"**Évolution des prix pour : {selected_prod}**")
    st.line_chart(sub_df.set_index("Date")["Prix_FCFA"])
    
    # 3. Tableau récapitulatif
    st.write("**Historique complet**")
    st.dataframe(df.sort_values(by="Date", ascending=False), width=1000)
else:
    st.info("En attente de données pour l'analyse...")