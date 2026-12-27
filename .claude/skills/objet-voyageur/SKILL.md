---
name: objet-voyageur
description: Crée une vidéo verticale de motion design où un seul objet réaliste (cerveau, micro, œil, montre...) remplace une lettre, monte en pivotant, grandit et glisse d'une idée à l'autre, sur fond gris clair avec ruban et grille, textes calés sur la voix. À utiliser pour le format « Objet 3D voyageur » (r4) de la bibliothèque, ou quand la personne demande un motion design 3D, un objet géant avec une liste, ou une vidéo comme celle du cerveau.
---

# Objet 3D voyageur

Répondre en français simple. S'inspirer du format, ne jamais reprendre l'image, le texte ou le compte de la vidéo de référence.

## Le principe
Ce n'est pas de la 3D animée. C'est **une seule image 3D très réaliste, détourée**, toujours vue sous le même angle, qui pivote à plat, grandit et glisse. L'impression de 3D vient de la lumière sur l'objet, du changement d'échelle et du ruban qui passe derrière. Il suffit donc d'une bonne image.

## Mesures de la référence (720 x 1280, 60 images/s, 9,9 s)
| Moment | Ce qui bouge | Durée |
|---|---|---|
| 0 s | Mot géant en fondu, objet gris à la place d'une lettre, tige avec flèche | 0,4 s |
| Sur la voix | Phrase sous le mot : chaque mot monte de 10 px environ ; mot clé rouge, plus grand | 0,3 s par mot |
| 2,1 s | L'objet en couleur entre par le bas, penché d'environ 100 degrés, ralentit, puis se redresse au centre | 0,5 s |
| 2,5 s | Le ruban se trace de haut en bas, la grille apparaît | 0,3 s |
| 3,2 s | L'objet grandit d'environ 1,6 fois et sort du cadre à droite | 0,35 s |
| 3,5 s | Liste en haut à gauche, une ligne par mot prononcé | 0,35 s |
| 5,7 s | Tout glisse : l'objet part en haut à gauche et sort du cadre à gauche, la liste s'efface | 0,5 s |
| 6,4 s | Seconde liste en bas à droite | 0,35 s |
| Pauses | L'objet dérive de quelques pixels, jamais immobile | continu |

Accélération et ralenti doux partout, aucun rebond, aucune coupe.

## Texture et décor
- Fond : blanc au centre, gris #E8E8E8 sur les bords.
- Ruban gris clair courbe, large d'environ 11 % de l'image, derrière l'objet.
- Grille de points et de lignes très pâle, du côté opposé au texte.
- Deux petits zigzags noirs au bord, seulement dans la première scène.
- Objet : matière lisse et légèrement brillante, plis profonds, lumière douce du haut, couleur saturée unique. C'est la seule couleur avec le mot clé.
- Textes : sans serif géométrique grasse (Montserrat) pour le mot géant ; serif italique contrastée (Playfair Display) pour les listes. Équivalents gratuits, à remplacer par les polices de la personne.

## Méthode
1. Lire les choix de la bibliothèque et transcrire la voix avec l'heure de chaque mot. Vérifier les noms propres avec la personne.
2. Trouver le mot dont une lettre peut devenir l'objet. Le mot doit rester lisible : un objet rond pour un o ou un a. Sinon garder le mot entier et poser l'objet dessus.
3. Obtenir l'image de l'objet, fond transparent, 1500 px environ :
   - objet simple : `modele/rendu3d.py` (Blender, gratuit, `pip install bpy`), à adapter ;
   - modèle gratuit CC0 : polyhaven.com ;
   - organe, personnage, forme complexe : Higgsfield. Annoncer le coût et attendre l'accord.
   Consigne d'image : « [objet], single glossy sculpted 3D render, smooth matte-satin surface, deep folds, soft studio light from above, saturated coral red, three-quarter side view, isolated, transparent background, no text ».
4. Copier `modele/`, y mettre `objet.png`, remplir `scenario.json`.
5. Trois images fixes à valider : `node rendu.js images 1.5 5 8`.
6. Rendu : `node rendu.js 0 1` puis assemblage avec la voix :
   `ffmpeg -r 60 -i images/%05d.jpg -i voix.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -shortest video.mp4`
   Pour aller plus vite, lancer plusieurs `node rendu.js partie total` en même temps (`0 4`, `1 4`...).
7. Son : volume final autour de -14 LUFS, souffle léger à chaque déplacement, choc sourd quand l'objet se pose.
8. Vérifier une planche d'images : aucun texte sur un autre texte, objet jamais devant un mot utile, 12 % libres en haut et 20 % en bas pour TikTok.

## scenario.json
- `titre` : `avant` et `apres` entourent la lettre remplacée, `petit` est le mot au-dessus, `phrase` liste `[mot, seconde]`, `cle` est le mot en couleur.
- `etapes` : `cote` (`droite` ou `gauche`) est le côté où sort l'objet, `debut` le départ du mouvement, `liste` les `[ligne, seconde]`. La première étape contient aussi `entree`, l'heure où l'objet arrive du bas.
- Plus de deux étapes possibles : l'objet alterne les côtés.
