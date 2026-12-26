# Réseaux sociaux Haveo

Outil qui produit les posts Instagram et Facebook : visuels 1080 × 1350, légendes, textes alternatifs, calendrier et aperçu du profil. Même principe que l'étude de marché et l'audit : tu ne modifies qu'une fiche, le script fait le reste.

## Principe

```
posts.json  ──►  node generer.mjs  ──►  sortie/visuels/*.jpg
                                        sortie/a-la-une/*.png   (couvertures)
                                        sortie/stories/*.jpg
                                        sortie/legendes.md
                                        sortie/index.html   (aperçu du profil)
```

## Le code couleur

La couleur d'un post **n'est jamais choisie à la main** : elle vient de sa place dans `posts.json`, dans l'ordre de `reglages.couleurs` (corail, sable, vert, puis on recommence).

Sur le profil, le post le plus récent est en haut à gauche et chaque nouveau post pousse les autres d'une case. Avec 3 couleurs et 3 colonnes, chaque colonne garde une seule couleur, quel que soit le nombre de posts. L'aperçu (`sortie/index.html`) le montre : fais varier « Grille après le post n° ».

Pour garder la grille propre :
- ne supprime pas, n'archive pas et n'épingle pas de post (un post retiré décale toutes les couleurs) ;
- un logement se publie en carrousel avec le modèle `logement` : seule la couverture apparaît dans la grille, et elle prend la couleur du tour ;
- publie 9 posts (3 lignes pleines) avant de faire connaître le compte.

## Post logement (carrousel)

Modèle `logement`, plusieurs images dans un seul post (20 au maximum) :

1. **La couverture** : la photo principale (`couverture`) dans un cadre de la couleur du tour, avec `label` (quartier, ville), `titre` et `texte`. C'est la seule image visible dans la grille, donc le code couleur est respecté.
2. **Une image par photo** (`photos`) : la photo en plein cadre, avec le nom de la pièce (`piece`) en petite étiquette.
3. **L'image de fin** (`fin`, facultative) : un appel à l'action aux couleurs du tour.

Les fichiers sortent numérotés dans l'ordre de publication : `haveo-10-<id>-01.jpg`, `-02.jpg`… Publie-les dans cet ordre, dans un seul post. Sur Facebook, même chose : un post avec plusieurs photos. Mets les photos dans `photos/` à côté de `posts.json` (format portrait de préférence : elles sont recadrées en 4:5).

## Carrousel sur n'importe quel post

Ajoute un champ `carrousel` à un post : la première image reste le visuel du modèle (donc la grille ne change pas), puis viennent les images de détail, une idée par image, avec le même gabarit :

```json
"carrousel": {
  "label": "Nos services",
  "images": [ { "icone": "camera", "titre": "Annonce\n**et photos.**", "texte": "…", "points": ["…", "…"] } ],
  "fin": { "titre": "…", "texte": "…", "bouton": "Nous écrire", "note": "…" }
}
```

Exemple : le post 2 (services). À réserver aux posts trop chargés pour être lus sur une seule image.

## La suite après le lancement

Le bloc `suite` de `posts.json` contient les thèmes (piliers), le calendrier des 4 semaines suivantes, la routine stories et ce qu'il faut regarder chaque semaine. Le générateur calcule la date, le numéro et la couleur de chaque post. Un Reel (`"grille": false`) ne prend pas de case : décoche « Afficher dans la grille du profil » en le publiant.

## Stories à la une

Dans `aLaUne` : une entrée par rond du profil (`titre`, `icone` de la couverture, `couleur`), avec ses `stories`. Aujourd'hui : Services (6), Offre (5), Zone (2), Contact (1). Quand tu auras de belles photos de logements, ajoute une à la une « Logements ».

Une story (1080 × 1920) est faite de blocs facultatifs, affichés dans cet ordre :
`badge`, `icone`, `label`, `offre` (le gros « 1er mois offert »), `titre`, `texte`, puis un seul bloc parmi `cartes`, `points` (avec `"colonne": true` pour une seule colonne), `etapes`, `departements`, `contacts`, puis `alerte`, `bouton`, `note`.
`conseil` n'apparaît pas sur l'image : c'est une consigne pour toi, affichée dans l'aperçu (par exemple, où poser le sticker « Lien »).

Le haut (250 px) et le bas (300 px) d'une story sont cachés par Instagram : le générateur n'y met que le logo, et il signale tout contenu qui déborde.

## Ajouter un post

Le plus simple, dans Claude Code :

> « Nouveau post Instagram : photo du T2 rue de la Roquette, prêt à accueillir. Voici la photo. »

À la main : copier un bloc de `posts` dans `posts.json`, l'ajouter **à la fin**, changer `id`, `jour`, `contenu`, `legende`, `hashtags`, `alt`, puis `node generer.mjs`.

| Champ | Rôle |
|---|---|
| `modele` | `presentation`, `grille`, `etapes`, `checklist`, `offre`, `liste`, `methode`, `estimation`, `zone`, `logement`, `mythes` (carrousel « Mythe ou réalité ? »), `coulisses` (carrousel étape par étape) |
| `jour` | Nombre de jours après `reglages.lancement` (la date est calculée) |
| `contenu.titre` | `\n` = retour à la ligne, `**…**` = partie en couleur, le point final devient le point du logo |
| `legende` | Une ligne par élément, `""` pour une ligne vide. La 1re ligne est l'accroche : moins de 125 caractères, c'est tout ce qu'on voit avant « … plus » |
| `hashtags` | Sans `#`, 5 au maximum. Facebook garde les 2 premiers |
| `alt` | Texte alternatif (Instagram : Paramètres avancés › Accessibilité) |
| `contrat` | Articles du contrat qui justifient le post. Jamais publié |
| `statut` | Absent = prêt. `proposition` = à valider. `exemple` = modèle, à ne pas publier |

### Jetons dans les légendes

| Jeton | Instagram | Facebook |
|---|---|---|
| `{lien}` | lien en bio | `profil.lien` |
| `{finOffre}` | vide, ou « , jusqu'au … » si `reglages.finOffre` est rempli | idem |
| `{zone}` | `reglages.zone` | idem |

## Les contrôles

À chaque génération, le script arrête tout si :
- un mot de `reglages.motsInterdits` apparaît (gestion locative, mandat, piloter, garanti, 7j/7…) ;
- un post a plus de 5 hashtags, une légende dépasse 2 200 caractères, la bio dépasse 150 caractères ;
- un jeton, un modèle ou une icône est inconnu.

Il signale aussi : une accroche de plus de 125 caractères, un texte entre crochets à compléter, un texte qui déborde du visuel ou qui est trop près du bord (la grille recadre en 3:4), une police qui ne s'est pas chargée.

## Icônes

`camera`, `key`, `bed`, `message`, `chart`, `filecheck`, `user`, `euro`, `sliders`, `calendar`, `search`, `filetext`, `house`, `bell`, `check`, `arrow`, `gift`, `mappin`, `phone`, `whatsapp`, `mail`, `globe`.

## Prérequis

Node 18 ou plus, Playwright (`npm i -g playwright`) et une connexion pour la police Plus Jakarta Sans. Les logos viennent de `brand/logo/`.

## Style « edito » (tous les posts et les stories)

Fond blanc, titres en Instrument Serif avec un mot en italique corail (`**mot**`), vraies photos intégrées, logo Haveo en haut et en pied. Objectif : autant d'image que de blanc sur la grille.
Chaque post `edito` est un carrousel : `contenu.rubrique` (petit titre en haut) et `contenu.images`, une liste d'images de cinq types :

- `fond` : photo plein cadre avec voile sombre, texte blanc en bas ;
- `clair` : photo claire plein cadre, texte foncé en haut (pour une photo avec un mur blanc) ;
- `carte` : photo en haut, encart blanc qui chevauche la photo ;
- `texte` : texte seul sur blanc ;
- `fin` : photo plein cadre, encart blanc avec l'appel à l'action.

Champs possibles : `photo`, `cadrage` (ex. `center 30%`), `kicker`, `num`, `titre`, `grand`, `taille: "xl"`, `ligne` (Faux, Vrai…), `texte`, `sous`, `liste`, `points`, `cta`, `note`.
Une story à la une avec un `type` utilise les mêmes images au format 1080 × 1920 ; `style: "edito"` sur une rubrique à la une donne une couverture claire.

Les photos sont dans `photos/unsplash/` (voir `CREDITS.md`) : pas de personnes, plutôt des logements propres et lumineux, peu de tour Eiffel. À remplacer par de vraies photos de logements Haveo dès que possible.
