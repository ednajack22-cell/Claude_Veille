# Lire la carte d'idées — guide

Page à ouvrir : `graphify-out\graph3d.html` (double-clic). Nouvelle page du 24 nov. 2026 (maquette B choisie par l'utilisateur). Après chaque `/research-watch ideas`, relancer `python tools/viz/make_graph3d.py`. La carte Graphify d'origine reste ouvrable seule : `graphify-out\graph.html` (lien dans **Réglages**).

## 1. La page en un coup d'œil
| Zone | Ce qu'on y fait |
|---|---|
| **En haut, les trois étapes** | **1 Explorer les sujets** → **2 Repérer un trou** → **3 Vérifier une piste** : c'est le chemin qui mène à un article. Cliquer une étape affiche sa liste à droite. |
| **Au centre, la carte** | Deux vues (boutons en haut à gauche) : **Vue sujets** (une bulle par sujet) et **Vue nœuds** (les fiches et concepts). **2D / 3D** pour les deux. |
| **À droite, le panneau** | La liste de l'étape en cours, ou le détail de ce qui est choisi (sujet, trou, piste, fiche). Tout y est cliquable. |
| **Recherche** (en haut à droite) | Un sujet, une fiche (ex. `ART-165`) ou une piste (ex. `LEAD-004`). |
| **Réglages** | Noms sur la carte, nombre de nœuds affichés en vue nœuds, liens devinés, triangles bleus, taille, couleur, disposition. Gardés pour la prochaine ouverture. |

Une seule sélection pilote tout : choisir un élément dans la liste, sur la carte ou par la recherche allume la carte, éteint le reste et remplit le panneau. Clic dans le vide de la carte = tout réafficher.

## 2. Les deux vues
**Vue sujets** (ouverture par défaut). Une bulle par sujet (communauté de nœuds très liés, calculée automatiquement : 49 en novembre 2026). Taille = **influence** (part du rôle de passerelle tenue par le sujet). Trait = liens entre sujets, plus épais quand ils sont nombreux. **Pointillé orange = un trou.** Clic = choisir un sujet ; **double-clic = ouvrir ses nœuds**.

**Vue nœuds.** Les nœuds : une fiche (SIG, ART, LEAD), un concept ou un résultat tiré d'une fiche. Couleur = sujet ; **or = piste LEAD** ; taille = nombre de liens (ou rôle de passerelle, dans Réglages). Trait gris = lien écrit dans les fichiers ; **trait rouge = lien deviné** par les sous-agents d'extraction (INFERRED ou AMBIGUOUS) : une hypothèse, pas une preuve. Par défaut, seuls les 150 nœuds les plus reliés sont affichés (Réglages : 100 à tous) ; les nœuds de la sélection, les pistes et les membres des groupes restent toujours visibles.

**Triangles bleus (vue nœuds, 2D et 3D).** Une surface bleue englobe un **groupe de fiches** : 3 à 8 nœuds que les sous-agents ont réunis parce qu'ils défendent ensemble une même idée, sans forcément se citer (33 groupes). Les 33 sont affichés en bleu léger ; un groupe choisi (étape 1, liste « Groupes de fiches ») s'affiche en bleu franc avec ses fiches dans le panneau. Utile pour ébaucher une section de revue de littérature, voir les preuves d'une piste (plusieurs groupes portent le nom d'une piste) ou repérer une idée qui traverse plusieurs sujets (un groupe aux couleurs différentes). Réglages : « Triangles bleus » pour les masquer.

## 3. Les trois étapes
**1 Explorer les sujets.** Liste des 4 sujets principaux et des sujets latents, avec leur influence ; puis les **groupes de fiches** (33 regroupements nommés par les sous-agents, ex. les études qui montrent que les superviseurs ne détectent pas les erreurs de l'IA). Un sujet choisi montre : les pistes qui s'appuient dessus, les trous qui le touchent, ses fiches et ses concepts principaux.

**2 Repérer un trou.** Un trou = deux sujets influents presque sans lien direct (pistes de la veille exclues) : c'est là qu'une question d'article peut naître. Chaque trou porte un statut :
- **déjà traité** : vérifié par la veille (`notes/05_IDEA_MAP.md`, section 10) ; le panneau dit quand, le verdict et la piste qui l'a repris ;
- **à examiner** : nouveau, à vérifier au prochain `/research-watch ideas`.
Le trou choisi montre A en orange, B en bleu, le **sujet pont** en blanc, et les **fiches passerelles** : des nœuds qui touchent déjà les deux sujets, avec leur chemin A → passerelle → B (flèche rouge = lien deviné). Puis les fiches de A et de B, et « Trou suivant ».

**3 Vérifier une piste.** Les 20 pistes de la matrice (`notes/01_LEADS_MATRIX.md`, section B) avec leur statut. Une piste choisie allume ses fiches sur la carte et liste : son statut complet, les sujets concernés, ses fiches (celles de la matrice), et les liens vers la matrice et la synthèse dans Obsidian. Les fiches ajoutées après la dernière construction de la carte sont signalées « pas encore sur la carte ».

## 4. Une fiche
Clic sur un nœud (ou une fiche du panneau) : titre, type, sujet, **pistes qui utilisent cette fiche**, lien **Ouvrir dans Obsidian** et vers le fichier, fiches et concepts liés. En vue sujets, choisir une fiche passe en vue nœuds.

## 5. Précautions
- Un trou dans la carte ne prouve pas un vide dans la littérature : il peut venir de ce que la veille n'a pas encore collecté. Chaque question se vérifie par des recherches avant de devenir une piste.
- Les groupes de fiches sont des regroupements proposés par les sous-agents à partir des résumés, pas des résultats.
- Les sujets (communautés) sont calculés sur tous les liens ; leurs noms sont donnés par Graphify.
