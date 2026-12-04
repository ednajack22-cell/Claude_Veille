# Démarrer avec Hermes — version 3
Ce pack remplace le cadrage précédent centré sur délégation/contrôle. Il contient des instructions de projet et des matrices vides ; aucune recherche n'a encore été exécutée.

1. Décompresser le ZIP dans un dossier dédié, par exemple D:\Hermes\projects\SI_Management_IA\veille. Ce chemin est une proposition, pas un emplacement détecté. Si une ancienne veille existe, conserver ses résultats et utiliser ce nouveau sous-dossier pour ce lancement.
2. Vérifier que le dossier contient DEMARRER_DANS_HERMES.txt et notes/.
3. Dans le chat Hermes, donner le chemin réel du dossier et lui demander de lire DEMARRER_DANS_HERMES.txt puis d'exécuter la mission. Autre possibilité : copier tout le texte de ce fichier dans le chat, en précisant le chemin.
4. Consulter à la fin notes/03_SYNTHESE_ET_PISTES.md et notes/01_MATRICE_DES_PISTES.md. Les preuves scientifiques détaillées se trouvent dans l'autre matrice et les fiches.

Pour continuer : « Lis l'état de veille, les matrices et le journal. Approfondis les 3 à 5 pistes provisoirement prioritaires, cherche les études qui pourraient les invalider et les données réellement accessibles. Mets à jour les mêmes fichiers en conservant les IDs et en indiquant ce qui change. »

Pour une nouvelle veille ultérieure : « Reprends à partir de l'état de veille ; recherche les nouveautés depuis le dernier cycle, conserve les références existantes et réévalue les pistes à partir des nouvelles preuves. »

Le pack n'installe pas de skills et ne modifie pas Claude API. Aucune automatisation récurrente n'est créée. Les limites de requêtes servent à maîtriser le premier cycle, pas à certifier une revue systématique ni une exhaustivité scientifique.


## Continuer dans Claude avec le contexte complet
1. Ouvrir une nouvelle conversation dans Claude.
2. Joindre la version 3 de Hermes_Demarrage_Matrice.zip (ce fichier ZIP).
3. Décompresser aussi le ZIP sur votre ordinateur et ouvrir PROMPT_FINAL_POUR_CLAUDE.md.
4. Copier tout le contenu de ce prompt dans Claude et l'envoyer avec le ZIP joint.
5. Le prompt explique le rôle de Claude, les objectifs, le contenu du ZIP et la mission à exécuter dans Hermes. Il ne suppose aucun accès automatique de Claude au disque Windows.
Si Claude ne peut pas lire un ZIP, joindre individuellement les fichiers Markdown et TXT extraits. Pour un audit des skills, joindre séparément skills.zip : il n'est pas inclus dans ce pack.
Le prompt destiné directement à Hermes reste DEMARRER_DANS_HERMES.txt. Ne pas confondre ce lancement avec le transfert de contexte à Claude.
