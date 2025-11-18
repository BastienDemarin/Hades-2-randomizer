import os 
import random

def list_subfolders(dossier_principal):
    """
    Liste tous les sous-dossiers d'un dossier donné.

    :param dossier_principal: Chemin du dossier racine
    :return: Liste des sous-dossiers (chemins complets)
    """
    sous_dossiers = []
    for element in os.listdir(dossier_principal):
        chemin = os.path.join(dossier_principal, element)
        if os.path.isdir(chemin):
            sous_dossiers.append(chemin)
    return sous_dossiers


def list_aspect(dossier_principal, extensions=('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff')):
    """
    Liste tous les fichiers image dans un dossier (sans explorer les sous-dossiers),
    et retourne un dictionnaire contenant les chemins complets et les noms de fichiers.

    :param dossier_principal: Chemin du dossier contenant les images
    :param extensions: Extensions de fichiers à considérer comme images
    :return: Dictionnaire avec deux clés : 'chemin' et 'image'
    """
    chemins = []
    images = []

    # Parcourt uniquement le dossier courant (pas de récursivité)
    for fichier in os.listdir(dossier_principal):
        chemin_complet = os.path.join(dossier_principal, fichier)
        if os.path.isfile(chemin_complet) and fichier.lower().endswith(extensions):
            chemins.append(chemin_complet)
            images.append(fichier)

    return {"chemin": chemins, "image": images}


def draw_random_weapon_aspects(aspects_dict: dict, num_weapons=1, num_aspect=1):
    final_draw = {}

    # Liste des armes disponibles
    weapons = list(aspects_dict.keys())
    weapons_index = list(range(len(weapons)))

    for _ in range(num_weapons):
        if not weapons_index:
            break

        chosen_index = random.choice(weapons_index)
        chosen_weapon = weapons[chosen_index]
        weapons_index.remove(chosen_index)

        # Récupération des aspects pour cette arme
        aspects_data = aspects_dict[chosen_weapon]
        images = aspects_data["image"]
        paths = aspects_data["chemin"]

        aspects_index = list(range(len(images)))
        chosen_aspects = []

        for _ in range(num_aspect):
            if not aspects_index:
                break

            chosen_index_a = random.choice(aspects_index)
            aspects_index.remove(chosen_index_a)

            chosen_aspects.append({
                "image": images[chosen_index_a],
                "chemin": paths[chosen_index_a]
            })

        # Stocke le résultat pour l’arme choisie
        final_draw[chosen_weapon] = chosen_aspects
    return final_draw


