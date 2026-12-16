#!/usr/bin/env python3
"""Prépare les images des zones : hero 3:2 (2000 px) + carte 4:5 (800x1000) en WebP.
Sources = photos fournies par James. Rien n'est inventé : simples recadrages."""
import os
from PIL import Image

UP = "/root/.claude/uploads/56b19d03-dc8e-54ad-b565-23952c6fb8dc/"
OUT = os.path.join(os.path.dirname(__file__), "..", "img")
os.makedirs(OUT + "/deps", exist_ok=True)
os.makedirs(OUT + "/villes", exist_ok=True)

def crop(im, ratio, fx, fy):
    w, h = im.size
    if w / h > ratio:
        cw, ch = round(h * ratio), h
    else:
        cw, ch = w, round(w / ratio)
    x = min(max(round(fx * w - cw / 2), 0), w - cw)
    y = min(max(round(fy * h - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))

def export(src, dest, hero_f, card_f, bottom_cut=0.0, hero_w=2000):
    import glob
    im = Image.open(glob.glob(UP + src + "-image.*")[0]).convert("RGB")
    if bottom_cut:
        im = im.crop((0, 0, im.width, round(im.height * (1 - bottom_cut))))
    hero = crop(im, 3 / 2, *hero_f)
    q = 74
    if hero.width > hero_w:
        hero = hero.resize((hero_w, round(hero_w / 1.5)), Image.LANCZOS)
    elif hero.width < 1900:
        # petite source (photo trouvée sur le web) : agrandie avec un filtre de qualité + léger renforcement,
        # et compression plus douce pour ne pas ajouter de flou ni d'artefacts. Aucun détail n'est inventé.
        from PIL import ImageFilter
        hero = hero.resize((hero_w, round(hero_w / 1.5)), Image.LANCZOS)
        hero = hero.filter(ImageFilter.UnsharpMask(radius=2.0, percent=60, threshold=2))
        q = 88
    hero.save(dest + ".webp", "WEBP", quality=q, method=6)
    if card_f:
        card = crop(im, 4 / 5, *card_f)
        card = card.resize((800, 1000), Image.LANCZOS) if card.width >= 800 else card.resize((800, 1000), Image.BICUBIC)
        card.save(dest + "-card.webp", "WEBP", quality=76, method=6)
    print(dest, hero.size, os.path.getsize(dest + ".webp") // 1024, "Ko")

# départements : (fichier source, focus hero, focus carte, rognage bas)
DEPS = {
    "paris":              ("3b186c6d", (0.5, 0.5),  (0.70, 0.5), 0),
    "seine-et-marne":     ("e476d284", (0.5, 0.5), (0.5, 0.5),  0),
    "yvelines":           ("46ba8b9e", (0.5, 0.5),  (0.5, 0.5),  0),
    "essonne":            ("2af77ba6", (0.45, 0.5), (0.45, 0.5), 0),
    "hauts-de-seine":     ("8c7fd891", (0.4, 0.5),  (0.40, 0.5), 0),
    "seine-saint-denis":  ("2f9e52fd", (0.34, 0.5), (0.34, 0.5), 0),   # Parc de la Villette (Pantin), choix de James
    "val-de-marne":       ("656dc36a", (0.5, 0.45), (0.50, 0.5), 0),
    "val-d-oise":         ("7dba8274", (0.5, 0.4),  (0.5, 0.5),  0),
}
for slug, (src, hf, cf, cut) in DEPS.items():
    export(src, f"{OUT}/deps/{slug}", hf, cf, cut)

# Cartes du carrousel de la page « Zones d'intervention » : photos choisies par James (seule la carte change, pas la page du département)
CARTES = {
    "seine-saint-denis": ("2f9e52fd", (0.34, 0.5)),   # Parc de la Villette (Pantin) : la Géode
}
from PIL import ImageFilter as _IF
import glob as _gl
for slug, (src, cf) in CARTES.items():
    _im = Image.open(_gl.glob(UP + src + "-image.*")[0]).convert("RGB")
    _c = crop(_im, 4 / 5, *cf).resize((800, 1000), Image.LANCZOS).filter(_IF.UnsharpMask(radius=1.5, percent=40, threshold=2))
    _c.save(f"{OUT}/deps/{slug}-card.webp", "WEBP", quality=84, method=6)
    print("carte", slug, _c.size)

# la basilique (ancienne image du département) reste la photo de la page Saint-Denis
export("4f9e8cac", f"{OUT}/villes/seine-saint-denis-saint-denis", (0.55, 0.5), None, 0.15)

# photos déjà fournies pour quelques villes / quartiers (sinon : emplacement « image à ajouter »)
VILLES = {
    "yvelines-versailles":              ("389f8425", (0.5, 0.5)),
    "seine-et-marne-fontainebleau":     ("35685080", (0.5, 0.38)),
    "hauts-de-seine-courbevoie-puteaux": ("be4d0fb5", (0.5, 0.5)),
    "paris-tour-eiffel":                ("2209fb8d", (0.5, 0.5)),
    "paris-ile-de-la-cite":             ("1641c208", (0.5, 0.5)),
    "paris-montmartre":                 ("ebae12b7", (0.5, 0.5)),
    # lot 2 (photos choisies par James)
    "seine-et-marne-provins":           ("00e86fa2", (0.5, 0.4)),
    "seine-et-marne-barbizon":          ("726934e7", (0.5, 0.5)),
    "seine-et-marne-meaux":             ("99ce922a", (0.5, 0.55)),
    "yvelines-saint-germain-en-laye":   ("41c3a52e", (0.5, 0.5)),
    "yvelines-maisons-laffitte":        ("cfef9da1", (0.5, 0.5)),
    "yvelines-rambouillet":             ("a716cfcf", (0.5, 0.5)),
    "essonne-massy":                    ("a30f55e2", (0.5, 0.5)),
    "essonne-saclay":                   ("32c81233", (0.5, 0.5)),
    "essonne-milly-la-foret":           ("b273b271", (0.5, 0.5)),
    "essonne-etampes":                  ("94a5e7c5", (0.5, 0.5)),
    "essonne-dourdan":                  ("74f9a069", (0.5, 0.5)),
    # lot 3
    "hauts-de-seine-boulogne-billancourt": ("a9b8b7b8", (0.5, 0.55)),
    "hauts-de-seine-issy-les-moulineaux": ("5293127d", (0.5, 0.5)),
    "seine-saint-denis-saint-ouen":     ("b4dbab7c", (0.62, 0.5)),
    "seine-saint-denis-pantin":         ("2f9e52fd", (0.5, 0.5)),
    "seine-saint-denis-montreuil":      ("55ec0c54", (0.5, 0.3)),
    "hauts-de-seine-neuilly-sur-seine": ("c02d0f2e", (0.5, 0.5)),   # vue depuis l'Arc de Triomphe : avenue Charles-de-Gaulle (Neuilly) et La Défense au fond
    "val-de-marne-nogent-sur-marne":    ("40eecb5e", (0.5, 0.5)),   # halle Baltard de nuit, 738 px : petit, à remplacer si possible
    "val-d-oise-montmorency":           ("45302b6b", (0.5, 0.5)),   # identification par James, 656 px, a verifier
    "val-d-oise-cergy-pontoise":        ("8dee1769", (0.5, 0.55)),  # Axe majeur de Cergy (colonnades et plan d'eau), version améliorée par James (1736 px)
    "yvelines-chatou":                  ("4afad31e", (0.5, 0.5)),   # PROVISOIRE : source/auteur inconnus (version sans logo trouvée par James), à justifier ou remplacer avant publication
    "val-de-marne-charenton-le-pont":   ("2bd0965e", (0.5, 0.5)),
    "val-de-marne-saint-mande":         ("694dda19", (0.5, 0.6)),
    "val-d-oise-l-isle-adam":           ("549630a1", (0.5, 0.5)),
    "val-d-oise-auvers-sur-oise":       ("9a9332a2", (0.5, 0.5)),
}
for slug, (src, hf) in VILLES.items():
    export(src, f"{OUT}/villes/{slug}", hf, None)

# Aubervilliers : même photo, recadrage serré sur le conservatoire (on écarte le panneau de chantier à droite)
import glob as _g
_im = Image.open(_g.glob(UP + "3f0acc02-image.*")[0]).convert("RGB")
_w, _h = _im.size
_cw = round(_w * 0.80); _ch = round(_cw / 1.5)
_y0 = round(_h * 0.23)
_hero = _im.crop((0, _y0, _cw, _y0 + _ch)).resize((1800, 1200), Image.LANCZOS)
_hero.save(OUT + "/villes/seine-saint-denis-aubervilliers.webp", "WEBP", quality=80, method=6)
print("aubervilliers", _hero.size)

# Villejuif : version améliorée par IA fournie par James. Le bandeau « Groupe hospitalier Paul Guiraud » y a été inventé
# par l'outil (sur la photo d'origine c'est l'hôpital Gustave Roussy) : recadrage serré sur la gare, sans le bandeau.
_im = Image.open(_g.glob(UP + "61d92778-image.*")[0]).convert("RGB")
_w, _h = _im.size
_cw = round(_w * 0.85); _ch = round(_cw / 1.5)
_x0 = round((_w - _cw) / 2) ; _y0 = round(_h * 0.385)
_hero = _im.crop((_x0, _y0, _x0 + _cw, _y0 + _ch)).resize((2000, 1333), Image.LANCZOS)
_hero.save(OUT + "/villes/val-de-marne-villejuif.webp", "WEBP", quality=82, method=6)
print("villejuif", _hero.size, _im.size)
