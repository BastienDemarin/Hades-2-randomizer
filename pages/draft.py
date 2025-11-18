import streamlit as st
from src.utils import list_subfolders, list_aspect, draw_random_weapon_aspects
from src.oath import random_combination_for_target, draw_basic_fear
import re, os

# --- Constantes ---
PATH_TO_IMG = "assets/images/weapons" 
PATH_TO_OATH = "assets/images/oath_of_the_unseen"
PATH_TO_REGIONS = "assets/images/regions"

# --- Initialisation session state ---

# --- Sidebar principale ---

    

WEAPONS = list_subfolders(dossier_principal=PATH_TO_IMG)
WEAPONS_NAME = [re.split(r"[\\/]", x)[-1] for x in WEAPONS]
WEAPONS_ASPECT = {
    weapon: list_aspect(os.path.join(PATH_TO_IMG, weapon), '.png')
    for weapon in WEAPONS_NAME 
}

WEAPONS_LOGOS = [f"assets/images/weapons\{x}\melinoe.png" for x in WEAPONS[""]]

st.write(WEAPONS_LOGOS)

# --- Initialisation de l'état (persistance entre les clics)
if "images" not in st.session_state:
    st.session_state.images = WEAPONS_LOGOS

if "selected_images" not in st.session_state:
    st.session_state.selected_images = []

if st.session_state.images:
    clicked = WEAPONS_LOGOS(
        st.session_state.images,
        titles=[f"Image #{i}" for i in range(len(st.session_state.images))],
        div_style={"display": "flex", "justify-content": "center", "flex-wrap": "wrap"},
        img_style={"margin": "5px", "height": "200px"},
    )

    # si une image est cliquée
    if clicked != -1:
        selected = st.session_state.images.pop(clicked)
        st.session_state.selected_images.append(selected)
        st.rerun()
else:
    st.info("Toutes les images ont été sélectionnées 🎉")

