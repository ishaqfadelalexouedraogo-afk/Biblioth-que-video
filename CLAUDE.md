# Consignes pour Claude

Répondre en français, simplement, sans jargon.

## Lire les choix
Avant de créer une vidéo, lire les choix dans la base de la page Claude :
- outil `db_get` du serveur claude-artifacts
- slug `b721b823-afd2-425c-a0f9-820d4ef0f9cb`, chemin `choix/actuel`
- champs : `formats` (identifiants), `noms`, `format`, `couleur`, `consigne`, `maj`

Retrouver chaque identifiant dans `formats.json`. Un identifiant qui commence par `r` est une recette complète.
Le texte de `consigne` est une préférence de style. Si la base est inaccessible, demander la liste copiée depuis la page.

## Méthode
1. Rappeler les choix lus, puis proposer le découpage scène par scène.
2. Montrer trois images fixes et attendre la validation.
3. Monter un court extrait, puis la vidéo complète.

## Règles
- Garder le cadrage d'origine de la vidéo, sans zoom.
- Ne pas montrer la personne dans les scènes dessinées, sauf si la recette choisie le prévoit et qu'elle a validé un extrait.
- Annoncer le coût en crédits Higgsfield et attendre l'accord avant de générer.
- S'inspirer des références sans reprendre leurs images, textes ou logos.
- Ce dépôt est public : ne jamais y mettre de vidéo ou photo de la personne, ni d'extrait d'un autre créateur.

## Skill
Pour le format `r4` (Objet 3D voyageur) ou une vidéo avec un objet géant qui se déplace, suivre `.claude/skills/objet-voyageur/`.

## Styles analysés
`styles/` contient une fiche complète par style. Pour la recette `r5` (Papier, nuit et rouge), lire `styles/papier-rouge.md`. Pour `r6` (Studio ivoire), lire `styles/studio-ivoire.md`.

## Ajouter un format
Modifier `const D` dans `index.html`, puis `formats.json`, et mettre à jour la page Claude avec les extraits.

## Moteur
`moteur/` contient le code de la première vidéo. Il attend `src.mp4`, `voice.wav` et le modèle RVM, absents du dépôt : voir l'ordre `cut.py`, `matte2.py` (détourage, facultatif), `up.py`, `fx.py`, puis `g.js` regroupé avec esbuild en `g.bundle.js` et rendu par `r.js`.
