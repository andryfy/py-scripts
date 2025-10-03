import mysql.connector
from rapidfuzz import fuzz, process
import unicodedata
import pandas as pd

# Configuration de la base de données
DB_CONFIG = {
    'host': 'localhost',
    'user': 'votre_utilisateur',
    'password': 'votre_mot_de_passe',
    'database': 'votre_base'
}

# Liste des noms à rechercher
NOMS_RECHERCHES = [
    "RALISINIAINA TAMBIFITIAVANA",
    "RAVOLOLOMAHARO FITIAVANA JULIANA",
    "FALIARIMANANA TOLOTRINIAINA MARIA ROSELINA",
    "JIONARINESTA ZOHASINA TANTELY",
    "RATAHINJANAHARY NJIVAMALALA ROMAIRON",
    "RAKOTOVAO ANDRIANARIVELO MANDATIANA SAROBIDY",
    "RAHARINIRINA HERITIANA",
    "RANDRIANIRINA TAHINA FIDY OELISON",
    "MIHARIMANANA ORNELLA ELISAH",
    "RAZAFIARISOA ANICAT STEPHANA",
    "RAKOTOARISOA RAVO",
    "RAKOTONOMENJANAHARY ANDRITIANA MAXIME",
    "RAMAROZATOVO NICOLAS",
    "RAVOLOLOMANJATO SOLONIRIANA GEORGINE",
    "RAHARINANTENAINASOA FLORENCE",
    "ANDRIAMPENOMANANA NEKENATINA FANIAH",
    "RAZAFINANA JEHOVAHNIE ERNESTINE",
    "ANDRIANANDRASANA FANOMEZANA RAKOTONIAINA",
    "RAJOELISON MAMITIANA CHRISTOPHE",
    "MAMISOA HANITRINIAINA ORTENCE",
    "TOLOTRINIAVO TSIORIFITIA",
    "RAHOLINIRINA THANIA",
    "RASAMISON LOUIS JEAN JACQUES",
    "RAHOLINTSALAMA NAROVANA SAROBIDY NISSA",
    "FANATENANA ZINTIATIANA ZAZY",
    "HERINTSOA SAMBATRA ORLANDO",
    "TSIORIMBOLA MANANTENA SITRAKA ANTONY",
    "RAKOTONDRAMIADANA MANDA TAHIANA HARISOA",
    "RAKOTOMALALA SANTATRINIAINA ERIC",
    "RATOLOJANAHARY HENINTSOA IRÈNE NICOLE",
    "RANDRIAMIAVISOA TAFITALAZA",
    "RASOANAIVO HARIMANDA",
    "NOMENJANAHARY HERINOTIAVINA SANDRINAH",
    "RAZANAMAMY NIRINA KANTO MIORA",
    "RAMAROSON RICHARD",
    "RAIVOMANANA HARISOA",
    "MAMINIRINA MARIE LYDIA",
    "RAVELOSON MAHERINANDRASANA MARIO",
    "RAKOTONIRINA ROLLAND",
    "HELINANDRASANA MIONONTSOA VONIFANJA",
    "RAZAFINDRADOARA SANDRA",
    "RANDRIAMAMONJISOA TSIFERANA JACQUOT LANDRY",
    "RASOAMBOLAMANA LUCETTE PERCY MARIE CLAIRE",
    "RANIVOHARIJAO MIANTSA SITRAKINIAVO",
    "RAHERIMALALA EPHRAGIE CAROLIA",
    "RAHARIMALALA VOLASOA MARCELLINE",
    "RAVAOMALALA",
    "RAKOTOMALALA FANOMEZANTSOA NEHEMIA",
    "MALALARISOA ANJATIANA HASINA",
    "RAZAFINIMANJA JOSETTE VIVIANE",
    "RABEARISOA RIANTSOA JAMES TONG",
    "RAHARIMALALA HANITRINIAINA ANDY-TIANA SAROBIDY SANDRINAH",
    "RAKOTOARISOA STÉPHAN MARIUS",
    "RANDRIANANTOANDRO VOLARINDRA SIMONE",
    "RANDRIAMAHAFALY MIOVA",
    "RAFIDILALAINA JEAN HERY MAMPIONONA FANIRY",
    "RATOLOJANAHARY HERILALAINA ROGER",
    "RAOELINA NIAINA KALINA",
    "RAHARINIRINA MAMITIANA FITIAVANA",
    "RAZATOVO ALAIN GEORGES",
    "RASOANIRINA RANJAMANANA",
    "RANIVOARISON TSIARO MIANTSA",
    "RASOLONARIMALALA MIALITIANA SUZELLE",
    "RALANTOARISOA MIREILLE PARISSA",
    "AMBININTSOA CHRISTIAN MENDRIKA",
    "RAMAMONJISOA BRUNO EMMANUEL",
    "RAFANOMEZANTSOA SITRAKANIAINA",
    "RAKOTONDRAZAKA JEAN BELLARMAI",
    "RAKOTOARISOA NAELAH",
    "ANDRIANAIVOMALALA STEEVEN",
    "HERIARIVELO FETRA",
    "RAMANANA MARIE CELINE",
    "MAMY NIRINA BERTIN",
    "RAZAFIMANDIMBY NAMBININA CHRISTINE",
    "ANDRIAMALALA ELYSÉ",
    "RAHARIMALALA TAHIANA",
    "RAVOLAMANANA LALAHARISOA SAMUELSONNE",
    "RAHARIMALALA ONINIAINA RODEL",
    "RAZAFINDRAKOTO FIDÈLE",
    "RAKOTOARIZAKA SAHONDRA LALAINA",
    "RASOARILALAO NOMENJANAHARY",
    "ANDRIANJANAHARY TOJO ODILON",
    "RAKOTOSOA ANDRINIAINA DOMINIQUE",
    "RAHERISALAMA MAHEFASOA TATAMO",
    "NOMENJANAHARY FANOMEZANTSOA OLIVA STACIA",
    "RAKOTOARISOA TOJONIRINA HARISON",
    "RANDRIANASOLO DIOSOA TSANTANIAINA BASILISSE",
    "RAZANAMALALA SYLVIE",
    "RAVOARINALA MITANTSOA ANGELINÀ",
    "RAVONIHASINA MANAMBINTSOA SARIAKA",
    "RANDIMBIARISON MIANTSA NIRINA SAROBIDY",
    "RAVOLOLOMANANA KOLOINA",
    "RAKOTONIRINA HENRI SAFIDINIAINA",
    "BENARISOA MBOLATIANA CHANTAL",
    "RAKOTOARIMALALA MAHEFA RIAMBETSO MAMITIANA",
    "RAHARIMALALA FITAHIANA ERICKA",
    "RANDRIANANTENAINA JACQUIS",
    "RASOANANTENAINA NOMENJANAHARY FINOANA",
    "TINA FANANTENANA FRANCK JEAN MAXIMILIEN",
    "SAFIDINJANAHARY HONORINE",
    "RANJARANIAINA VOLOLOTATAMO ROVASOA",
    "RAZAFINDRAIBE HAVOTRINIAINA FLAVIEN",
    "RAHELIARISON FANIRINTSOA TANACIA",
    "ANDRIANAIVOSOA SOLANGE",
    "RASOARIMALALA VOLATIANA LALAINA",
    "RANDRIAMAMPANDRY HENINTSOA",
    "EKEL TOMADY",
    "RAKOTOSON FANIRINTSOA JEAN ROLLAND",
    "RAFILANIAINA ANDRIAMIFIDY FITAHIANA",
    "RAVOLAHARIMALALA JACQUELINE",
    "RAZANDRY JOANITO COENNE",
    "RAZANABOLOLONA NIRIANA JULIE",
    "RAHERIMALALA BRUNO",
    "RANDRIANASOLO MAURICE BRUNO",
    "RALAINANDRASANA FENOMANANA",
    "RAKOTOANJAMANANA ONJANIAINA FANILONTSOA",
    "RAZAFINDRAMASY LOVASOA HAINGOTIANA",
    "RAVONIARISOA FINARITRA JULIANNA",
    "RANDRIAMANJATO TOJOSOA SEDERA",
    "HAINGONIRINA NOMEN'IAVO MIORA SAROBIDY",
    "RASOAMAMPIONONA MARIAH PAQUERETTE",
    "MANANJARA MAMISOA RINA",
    "ANDRINIAINA NJARATIANA",
    "RALAIVAO NAMBININA MARCEL",
    "RANIRINTSOA JEANNE ÉMILIENNE",
    "RANDRIANAMBININA SOLOMONA JEAN NICOLAS GEORGIA",
    "RAKOTOARIMA RAULAND",
    "RAVELOMANANTSOA ELODIE ONJA",
    "HAJANOMENA VALISOA MYLENAH",
    "RANDRIAMIHASIMBOLA JEAN CLAUDE",
    "RASAMBITIA NOMENJANAHARY TAFITA",
    "LOVASOA EUGÈNE"
]

def normaliser_texte(texte):
    """
    Normalise le texte en supprimant les accents et en mettant en majuscules
    """
    if not texte:
        return ""
    # Supprimer les accents
    texte_sans_accent = unicodedata.normalize('NFD', texte)
    texte_sans_accent = ''.join(char for char in texte_sans_accent 
                                 if unicodedata.category(char) != 'Mn')
    # Mettre en majuscules et supprimer les espaces multiples
    return ' '.join(texte_sans_accent.upper().split())

def rechercher_personnes(seuil_similarite=80):
    """
    Recherche les personnes dans la base de données avec correspondance floue
    
    Args:
        seuil_similarite (int): Score minimum de similarité (0-100)
    
    Returns:
        pandas.DataFrame: Résultats de la recherche
    """
    try:
        # Connexion à la base de données
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)
        
        # Requête pour récupérer toutes les personnes
        query = """
        SELECT
            p.id,
            p.name AS FULLNAME,
            u.username AS SMADA_ID,
            p.class_number AS CLASS_NUMBER,
            UPPER(p.department) AS DEPARTMENT
        FROM
            people AS p
        LEFT JOIN up_users_person_links AS link
            ON p.id = link.person_id
        LEFT JOIN up_users AS u
            ON link.user_id = u.id
        """
        
        cursor.execute(query)
        personnes_db = cursor.fetchall()
        
        print(f"📊 {len(personnes_db)} personnes trouvées dans la base de données")
        print(f"🔍 Recherche de {len(NOMS_RECHERCHES)} noms...\n")
        
        # Créer un dictionnaire des noms normalisés
        noms_normalises_db = {}
        for personne in personnes_db:
            nom_norm = normaliser_texte(personne['FULLNAME'])
            noms_normalises_db[nom_norm] = personne
        
        resultats = []
        
        # Pour chaque nom recherché
        for nom_recherche in NOMS_RECHERCHES:
            nom_recherche_norm = normaliser_texte(nom_recherche)
            
            # Recherche de la meilleure correspondance
            meilleure_correspondance = process.extractOne(
                nom_recherche_norm,
                noms_normalises_db.keys(),
                scorer=fuzz.ratio
            )
            
            if meilleure_correspondance:
                nom_trouve_norm, score, _ = meilleure_correspondance
                
                if score >= seuil_similarite:
                    personne_info = noms_normalises_db[nom_trouve_norm]
                    
                    resultats.append({
                        'NOM_RECHERCHE': nom_recherche,
                        'NOM_TROUVE': personne_info['FULLNAME'],
                        'SCORE_SIMILARITE': score,
                        'SMADA_ID': personne_info.get('SMADA_ID', 'N/A'),
                        'CLASS_NUMBER': personne_info.get('CLASS_NUMBER', 'N/A'),
                        'DEPARTMENT': personne_info.get('DEPARTMENT', 'N/A'),
                        'STATUT': 'EXACT' if score == 100 else 'PROCHE'
                    })
                else:
                    resultats.append({
                        'NOM_RECHERCHE': nom_recherche,
                        'NOM_TROUVE': 'NON TROUVE',
                        'SCORE_SIMILARITE': score,
                        'SMADA_ID': 'N/A',
                        'CLASS_NUMBER': 'N/A',
                        'DEPARTMENT': 'N/A',
                        'STATUT': 'ABSENT'
                    })
            else:
                resultats.append({
                    'NOM_RECHERCHE': nom_recherche,
                    'NOM_TROUVE': 'NON TROUVE',
                    'SCORE_SIMILARITE': 0,
                    'SMADA_ID': 'N/A',
                    'CLASS_NUMBER': 'N/A',
                    'DEPARTMENT': 'N/A',
                    'STATUT': 'ABSENT'
                })
        
        cursor.close()
        conn.close()
        
        # Créer un DataFrame pandas
        df_resultats = pd.DataFrame(resultats)
        
        return df_resultats
        
    except mysql.connector.Error as err:
        print(f"❌ Erreur MySQL: {err}")
        return None
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return None

def afficher_statistiques(df):
    """Affiche les statistiques de la recherche"""
    if df is None or df.empty:
        return
    
    total = len(df)
    exacts = len(df[df['STATUT'] == 'EXACT'])
    proches = len(df[df['STATUT'] == 'PROCHE'])
    absents = len(df[df['STATUT'] == 'ABSENT'])
    
    print("\n" + "="*80)
    print("STATISTIQUES DE LA RECHERCHE")
    print("="*80)
    print(f"Total de noms recherches : {total}")
    print(f"Correspondances exactes  : {exacts} ({exacts/total*100:.1f}%)")
    print(f"Correspondances proches  : {proches} ({proches/total*100:.1f}%)")
    print(f"Non trouves              : {absents} ({absents/total*100:.1f}%)")
    print("="*80 + "\n")

def sauvegarder_resultats(df, fichier='resultats_recherche.csv'):
    """Sauvegarde les résultats dans un fichier CSV"""
    if df is not None:
        df.to_csv(fichier, index=False, encoding='utf-8-sig')
        print(f"Resultats sauvegardes dans: {fichier}")

# Programme principal
if __name__ == "__main__":
    print("Demarrage de la recherche floue...\n")
    
    # Rechercher avec un seuil de 80% de similarité
    resultats = rechercher_personnes(seuil_similarite=80)
    
    if resultats is not None:
        # Afficher les résultats
        print("\nRESULTATS DE LA RECHERCHE:")
        print(resultats.to_string(index=False))
        
        # Afficher les statistiques
        afficher_statistiques(resultats)
        
        # Sauvegarder les résultats
        sauvegarder_resultats(resultats)
        
        # Afficher les noms non trouvés
        non_trouves = resultats[resultats['STATUT'] == 'ABSENT']
        if not non_trouves.empty:
            print("\nNOMS NON TROUVES:")
            for nom in non_trouves['NOM_RECHERCHE']:
                print(f"  - {nom}")