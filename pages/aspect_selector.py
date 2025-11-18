import streamlit as st
import streamlit_nested_layout
from src.utils import list_subfolders, list_aspect, draw_random_weapon_aspects
from src.oath import random_combination_for_target, draw_basic_fear
import re, os

st.set_page_config(page_title=None, page_icon=None, layout="wide", initial_sidebar_state=None, menu_items=None)

# --- Constantes ---
PATH_TO_IMG = "assets/images/weapons" 
PATH_TO_OATH = "assets/images/oath_of_the_unseen"
PATH_TO_REGIONS = "assets/images/regions"

# --- Initialisation session state ---
for key in ["draw_result", "fear_result", "region_result"]:
    if key not in st.session_state:
        st.session_state[key] = None

# --- Sidebar principale ---
with st.sidebar:
    st.image("assets/images/logos/NocturnalArmsIcon.png", use_container_width=True)

    WEAPONS = list_subfolders(dossier_principal=PATH_TO_IMG)
    WEAPONS_NAME = [re.split(r"[\\/]", x)[-1] for x in WEAPONS]

    weapon_choice = st.pills(
        "Weapons Allowed",
        options=WEAPONS_NAME,
        selection_mode="multi",
        default=WEAPONS_NAME
    )

# Dictionnaire d’aspects disponibles
WEAPONS_ASPECT = {
    weapon: list_aspect(os.path.join(PATH_TO_IMG, weapon), '.png')
    for weapon in weapon_choice
}

# --- Contrôles dans la sidebar ---
with st.sidebar:
    st.divider()
    num_weapons = st.slider("Number of Weapons", 0, len(weapon_choice), 1)
    num_aspect = st.slider("Number of Aspects", 1, 4, 1)
    if st.button("Draw Aspects", use_container_width=True):
        st.session_state.draw_result = draw_random_weapon_aspects(
            WEAPONS_ASPECT, num_weapons, num_aspect
        )

    st.divider()
    st.image("assets/images/logos/ShrinePoint.png", use_container_width=True)
    fear_slider = st.slider("Fear Level Boundaries", value=(0, 67), step=1, max_value=67, min_value=0)
    if st.button("Draw Fear", use_container_width=True):
        fear_value = draw_basic_fear(lower_bound=fear_slider[0], upper_bound=fear_slider[1])
        st.session_state.fear_result = fear_value

    st.divider()
    if st.button("Draw Region", use_container_width=True):
        if draw_basic_fear(0, 2) == 0:
            st.session_state.region_result = "underworld"
        else:
            st.session_state.region_result = "surface"

# --- AFFICHAGE PRINCIPAL ---
st.header("Hades 2 Randomizer",divider="violet")




# --- Région tirée ---
if st.session_state.region_result:
    region_path = f"{PATH_TO_REGIONS}/{st.session_state.region_result}.png"
    st.markdown(f"### Region: **{st.session_state.region_result.capitalize()}**")
    st.image(region_path, width=85)

LAYOUT = st.columns(2)
with LAYOUT[0]:
    # --- Résultat du tirage d’armes/aspects ---
    if st.session_state.draw_result:
        st.markdown(f"### Weapon Aspects")
        result = st.session_state.draw_result
        cols = st.columns(len(result.keys())) # one column per weapon name
        for i in range(len(result.keys())):
            with cols[i]:
                weapon_names = list(result.keys())
                st.markdown(f"### {weapon_names[i]}")
                for path in result[weapon_names[i]]:
                    st.image(path["chemin"], width=103)
                    st.markdown(f"**{re.split(r"\.",path["image"])[0]}**")
            
with LAYOUT[1]:
    
    # --- Résultat du niveau de peur ---
    if st.session_state.fear_result is not None:
        fear_value = st.session_state.fear_result
        max_fear = 67
        percent = (fear_value / max_fear) * 100

        # Gradient dynamique
        if fear_value < 30:
            gradient = "linear-gradient(90deg, #6317FF, #7417FF)"
        elif fear_value < 45:
            gradient = "linear-gradient(90deg, #6317FF, #B217FF)"
        else:
            gradient = "linear-gradient(90deg, #6317FF, #F52791)"

        st.markdown(f"### Fear Level: {fear_value}")
        st.markdown(f"""
        <div style="
            background-color: #222;
            border-radius: 15px;
            height: 25px;
            width: 100%;
            overflow: hidden;
            box-shadow: inset 0 0 5px rgba(0,0,0,0.5);
        ">
            <div style="
                height: 100%;
                width: {percent}%;
                background: {gradient};
                border-radius: 15px;
                transition: width 0.5s ease;
            "></div>
        </div>
        """, unsafe_allow_html=True)

        values, costs, total = random_combination_for_target(fear_value)
        st.write("##")
        cols = st.columns(7)
        for i, (name, cost) in enumerate(values.items()):
            col = cols[i % 7]
            col.image(f"{PATH_TO_OATH}/{name}.png", width=85)
            col.markdown(f"**{name.capitalize()} {cost}**")
