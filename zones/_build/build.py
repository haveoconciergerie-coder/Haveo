#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages « Zones d'intervention » (hub + 8 départements + villes).
Usage : python3 build.py        (écrit dans ../ : index.html, <dep>/index.html, <dep>/<ville>.html)
Les emplacements « image à ajouter » basculent automatiquement sur l'image dès que le fichier
img/villes/<departement>-<ville>.webp existe."""
import json, os, html
from data import DEPS, ORDER, LEGAL_DATE, LEGAL_SOURCES, SERVICES
from figs import FIGS, MARKET_IDF
from biens import BIENS
from d_period import PERIOD, CALM

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))
PREVIEW = False           # True = pastille « version de travail » + noindex (aperçu privé)
SITE_URL = "https://haveo-conciergerie.fr"
BY = {d["slug"]: d for d in DEPS}
ALT = {
  "paris": "Tour Eiffel et la Seine à Paris",
  "seine-et-marne": "Château de conte de fées à Disneyland Paris, en Seine-et-Marne",
  "yvelines": "Vue aérienne du château de Versailles",
  "essonne": "Vue aérienne d'Athis-Mons, en Essonne",
  "hauts-de-seine": "Le quartier de La Défense vu depuis la Seine",
  "seine-saint-denis": "Pelouse du parc de la Villette et la Géode, à Pantin",
  "val-de-marne": "Le donjon du château de Vincennes",
  "val-d-oise": "Le lac et le casino d'Enghien-les-Bains",
}
e = html.escape

def has(path):
    return os.path.exists(os.path.join(OUT, path))

def short(s, n=155):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"

# ---------- blocs communs ----------
def head(title, desc, zroot, canonical_path, jsonld=None, extra=""):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in (jsonld or []))
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{SITE_URL}/{canonical_path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="icon" type="image/svg+xml" href="{zroot}../images/favicon.svg?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="{zroot}../images/favicon-48.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="{zroot}../images/favicon-192.png?v=2">
<link rel="apple-touch-icon" href="{zroot}../images/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{zroot}assets/zones.css?v=6">
<script>document.documentElement.classList.add('js')</script>
{ld}{extra}</head>
"""

def nav(site, zroot):
    links = [("Simulateur", "index.html#simulateur"), ("Méthode", "index.html#methode"), ("Tarifs", "index.html#tarifs"),
             ("Services", "nos-services.html"), ("Zones d'intervention", None), ("FAQ", "index.html#faq")]
    desk = "".join(
        f'<li><a href="{zroot}index.html" class="active">{n}</a></li>' if h is None else f'<li><a href="{site}{h}">{n}</a></li>' for n, h in links)
    mob = "".join(
        f'<a href="{zroot}index.html" style="font-weight:800;">{n}</a>' if h is None else f'<a href="{site}{h}">{n}</a>' for n, h in links)
    return f"""<a href="#contenu" class="skip-link">Aller au contenu principal</a>
<nav class="nav" id="navbar" aria-label="Navigation principale">
  <div class="container nav-inner">
    <a href="{site}index.html" class="logo">haveo<span>.</span></a>
    <ul class="nav-links">{desk}</ul>
    <a href="{site}index.html#simulateur" class="btn btn-coral nav-cta">Estimer mes revenus</a>
    <button class="nav-toggle" id="navToggle" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobileMenu">{mob}<a href="{site}index.html#simulateur" class="btn btn-coral" style="margin-top:12px;">Estimer mes revenus</a></div>
</nav>
"""

PHOTO_NOTES = {   # images retravaillées numériquement : à signaler comme telles
    ("val-d-oise", "cergy-pontoise"): "Image d'illustration retravaillée numériquement.",
    ("val-d-oise", "montmorency"): "Image d'illustration retravaillée numériquement.",
    ("val-de-marne", "villejuif"): "Image d'illustration retravaillée numériquement.",
}

def footer(site, zroot, note=""):
    deps = "".join(f'<li><a href="{zroot}{s}/index.html">{e(BY[s]["name"])}</a></li>' for s in ORDER)
    return f"""<footer class="footer" id="contact">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">haveo<span>.</span></div>
        <p class="footer-desc">Conciergerie Airbnb à Paris et dans toute l'Île-de-France. Nous nous occupons de tout pour que votre logement génère des revenus en toute sérénité.</p>
        <div class="footer-contact-info"><span style="user-select:all;cursor:text;">haveo.conciergerie@gmail.com</span></div>
      </div>
      <div>
        <h3>Navigation</h3>
        <ul class="footer-links">
          <li><a href="{zroot}index.html">Zones d'intervention</a></li>
          <li><a href="{site}index.html#simulateur">Simulateur</a></li>
          <li><a href="{site}index.html#methode">Méthode</a></li>
          <li><a href="{site}index.html#tarifs">Tarifs</a></li>
          <li><a href="{site}nos-services.html">Nos services</a></li>
          <li><a href="{site}index.html#audit">Nous contacter</a></li>
          <li><a href="{site}index.html#faq">FAQ</a></li>
        </ul>
      </div>
      <div>
        <h3>Nos zones</h3>
        <ul class="footer-links">{deps}</ul>
      </div>
      <div>
        <h3>Nos prestations</h3>
        <ul class="footer-links">
          <li><a href="{site}nos-services.html#communication-voyageurs">Communication voyageurs</a></li>
          <li><a href="{site}nos-services.html#menage-linge">Ménage et linge</a></li>
          <li><a href="{site}nos-services.html#optimisation-annonces">Annonces</a></li>
          <li><a href="{site}nos-services.html#tarification-dynamique">Tarification dynamique</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 Haveo Conciergerie. Tous droits réservés.</span>
      <div class="footer-legal"><a href="{site}mentions-legales.html#top">Mentions légales</a><a href="{site}mentions-legales.html#confidentialite">Politique de confidentialité</a><a href="#" id="manageCookies">Gérer les cookies</a></div>
    </div>
    {f'<p class="photo-note">{e(note)}</p>' if note else ''}
  </div>
</footer>
{'<div class="wip">Version de travail · non publiée</div>' if PREVIEW else ''}
<div class="cookie-banner" id="cookieBanner">
  <div class="cookie-inner">
    <p class="cookie-text">Ce site utilise des cookies pour mesurer l'audience et améliorer votre expérience. <a href="{site}mentions-legales.html#confidentialite">En savoir plus</a></p>
    <div class="cookie-buttons"><button class="cookie-btn cookie-btn-refuse" id="cookieRefuse">Refuser</button><button class="cookie-btn cookie-btn-accept" id="cookieAccept">Accepter</button></div>
  </div>
</div>
<script src="{zroot}assets/zones.js?v=3" defer></script>
<script src="{zroot}assets/consent.js?v=3" defer></script>
</body>
</html>
"""

def btns(site, cls_primary="btn btn-coral", cls_second="btn btn-outline-green"):
    return (f'<a href="{site}index.html#simulateur" class="{cls_primary}">Simuler mes revenus</a>'
            f'<a href="{site}index.html#audit" class="{cls_second}">Premier échange</a>')

def crumbs(items):
    lis = ""
    for i, (label, href) in enumerate(items):
        lis += f'<li><a href="{href}">{e(label)}</a></li>' if href else f'<li aria-current="page">{e(label)}</li>'
    return f'<nav class="crumbs" aria-label="Fil d\'Ariane"><ol>{lis}</ol></nav>'

def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + "/" + p} for i, (n, p) in enumerate(items)]}

def hero(eyebrow, h1, img_path, alt, zroot_unused=""):
    if img_path:
        media = f'<img class="zh-img" data-ratio="1.5" src="{img_path}" width="2000" height="1333" alt="{e(alt)}" fetchpriority="high" decoding="async">'
    else:
        media = (f'<div class="zh-img ph" data-ratio="1.5" role="img" aria-label="Image à ajouter : {e(h1)}">'
                 f'<span class="ph-tag">Image à ajouter</span><span class="ph-name">{e(h1)}</span></div>')
    return f"""<div class="zh" aria-hidden="false">
  <div class="zh-media"><div class="zh-clip">{media}<div class="zh-shade"></div></div></div>
  <div class="zh-title"><p class="zh-eyebrow">{e(eyebrow)}</p><h1 class="zh-h1">{e(h1)}</h1></div>
  <div class="zh-hint" aria-hidden="true"><span>Faites défiler</span><i></i></div>
</div>
<div class="zh-spacer" aria-hidden="true"></div>
"""


# ---------- aides de rédaction ----------
CITY_REUSE = {   # images de département réutilisées pour la ville qu'elles montrent (décision de James)
    ("seine-et-marne", "val-d-europe"): "img/deps/seine-et-marne.webp",
    ("val-d-oise", "enghien-les-bains"): "img/deps/val-d-oise.webp",
    ("val-de-marne", "vincennes"): "img/deps/val-de-marne.webp",
}

def city_img(dep, city):
    p = f"img/villes/{dep['slug']}-{city['slug']}.webp"
    if has(p):
        return p
    r = CITY_REUSE.get((dep["slug"], city["slug"]))
    return r if r and has(r) else None

PARIS_AT = {
  "tour-eiffel": ("près de la tour Eiffel", "de la tour Eiffel"), "champs-elysees": ("aux Champs-Élysées", "des Champs-Élysées"),
  "ile-de-la-cite": ("sur l'île de la Cité", "de l'île de la Cité"), "quartier-latin": ("au Quartier latin", "du Quartier latin"),
  "saint-germain-des-pres": ("à Saint-Germain-des-Prés", "de Saint-Germain-des-Prés"), "le-marais": ("dans le Marais", "du Marais"),
  "montmartre": ("à Montmartre", "de Montmartre"), "opera-grands-boulevards": ("près de l'Opéra", "de l'Opéra"),
  "canal-saint-martin": ("près du canal Saint-Martin", "du canal Saint-Martin"), "bastille": ("à Bastille", "de Bastille"),
  "montparnasse": ("à Montparnasse", "de Montparnasse"), "batignolles": ("aux Batignolles", "des Batignolles"),
}

def at_of(d, c):
    """(« à X », « de X ») avec l'article et l'élision qui conviennent."""
    if d["slug"] == "paris":
        return PARIS_AT[c["slug"]]
    sh = c["short"]
    de = ("d'" if sh[:1] in "AEIOUYÉÈÎH" else "de ") + sh
    return "à " + sh, de

def cap(s):
    return s[:1].upper() + s[1:]

def loc(d):
    if d["prep"] == "dans": return "dans " + d["art"]
    if d["prep"] == "en": return "en " + d["name"]
    return "à " + d["name"]

def low(s):
    return s[:1].lower() + s[1:]

def join_fr(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " et " + items[-1]

def legal_answer(paris):
    if paris:
        return ("Oui, la Ville de Paris encadre la location courte durée. Le logement doit être enregistré et le numéro affiché dans l'annonce. Une résidence principale se loue au maximum 90 jours par an (limite appliquée à Paris depuis le 1er janvier 2025). "
                "Pour une résidence secondaire, une autorisation de changement d'usage est en plus nécessaire. Vérifiez votre situation auprès de la Ville de Paris avant de publier : nous vous aidons à y voir clair lors du premier échange.")
    return ("Oui, en règle générale. Depuis la loi Le Meur, un meublé de tourisme doit être enregistré auprès de sa commune et l'annonce doit afficher le numéro d'enregistrement (obligation généralisée à toutes les communes en 2026). "
            "Une résidence principale se loue au maximum 120 jours par an (90 si la commune l'a décidé) et une résidence secondaire peut demander une autorisation de changement d'usage. Les règles précises dépendent de votre commune : nous vérifions avec vous ce qui s'applique à votre logement avant la mise en ligne.")

ESTIM_A = ("Le simulateur Haveo donne une fourchette indicative en deux minutes, à partir de la surface, du type de bien et de la localisation. "
           "Elle ne remplace pas une étude personnalisée, que nous pouvons faire lors d'un premier échange.")

def sources_line():
    src = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in LEGAL_SOURCES)
    return (f'<p class="faq-src">Pour aller plus loin, les sources officielles : {src}. '
            f'Information générale, vérifiée le {LEGAL_DATE} : elle ne remplace ni les démarches auprès de votre commune ni l\'avis d\'un professionnel du droit.</p>')

def dep_faq(d):
    paris = d["slug"] == "paris"
    out = list(d["faq_special"])
    if not paris:
        names = [c["short"] for c in d["cities"]]
        out.append((f"Quelles villes Haveo couvre-t-il {loc(d)} ?",
                    f"Nous accompagnons des propriétaires à {join_fr(names)}. D'autres communes peuvent être étudiées lors du premier échange."))
    out.append((f"Comment estimer mes revenus {loc(d)} ?", ESTIM_A))
    return out

DEP_DESC = {
  "hauts-de-seine": "Conciergerie Airbnb à Boulogne-Billancourt, Neuilly, Issy-les-Moulineaux et La Défense. Haveo accompagne les propriétaires du 92.",
  "val-d-oise": "Conciergerie Airbnb à Enghien-les-Bains, L'Isle-Adam, Auvers-sur-Oise, Montmorency et Cergy-Pontoise. Haveo accompagne les propriétaires du 95.",
  "val-de-marne": "Conciergerie Airbnb à Vincennes, Nogent-sur-Marne, Saint-Mandé, Charenton et Villejuif. Haveo accompagne les propriétaires du 94.",
  "yvelines": "Conciergerie Airbnb à Versailles, Saint-Germain-en-Laye, Maisons-Laffitte, Rambouillet et Chatou. Haveo accompagne les propriétaires du 78.",
}
TITRE_VILLE = {
  "ile-de-la-cite": "Conciergerie Airbnb sur l'île de la Cité | Haveo",
  "courbevoie-puteaux": "Conciergerie Airbnb à Courbevoie et Puteaux | Haveo",
  "tour-eiffel": "Conciergerie Airbnb près de la tour Eiffel | Haveo",
}
DESC_VILLE = "{lieu} : annonce, arrivée autonome, ménage et linge. Règles locales, questions fréquentes et estimation de vos revenus."

def city_desc(d, c):
    """Description des pages ville/quartier (155 caractères maximum, sans « … »)."""
    at = at_of(d, c)[0]
    if d["slug"] != "paris":
        at = "à " + {"courbevoie-puteaux": "Courbevoie et Puteaux", "val-d-europe": "Val d'Europe et Chessy", "saint-ouen": "Saint-Ouen-sur-Seine",
                     "cergy-pontoise": "Cergy et Pontoise", "saint-germain-en-laye": "Saint-Germain-en-Laye"}.get(c["slug"], at[2:])
    out = DESC_VILLE.format(lieu=f"Conciergerie Airbnb {at}")
    if len(out) > 155:                      # repli : nom court du lieu
        out = DESC_VILLE.format(lieu=f"Conciergerie Airbnb {at_of(d, c)[0]}")
    assert len(out) <= 155, (c["slug"], len(out), out)
    return out

def city_faq(d, c):
    """6 questions identiques pour toutes les villes, adaptées au lieu (voir aussi rule_note)."""
    paris = d["slug"] == "paris"
    at, of = at_of(d, c)
    s = d["slug"]
    mairie = MAIRIE.get(c["slug"]) or f"la mairie {of}"
    de_mairie = ("des " + mairie[4:]) if mairie.startswith("les ") else ("de " + mairie)
    leads = [low(w[0]) for w in c["who"][:3]]
    if paris:
        jours = ("Une résidence principale se loue au maximum 90 jours par an à Paris (limite appliquée depuis le 1er janvier 2025). "
                 "Ce plafond concerne la résidence principale : une résidence secondaire n'y est pas soumise, mais elle demande une autorisation de changement d'usage. "
                 "Vérifiez votre situation auprès de la Ville de Paris : nous vous aidons à y voir clair lors du premier échange.")
        usage = ("Pas pour votre résidence principale louée dans la limite de 90 jours par an. Pour une résidence secondaire, oui : à Paris, la location courte durée demande une autorisation de changement d'usage, "
                 "dont les conditions sont fixées par la Ville (on parle d'autorisation plus que d'attestation). Nous vous accompagnons dans la démarche avant la mise en ligne.")
    else:
        jours = ("Une résidence principale se loue au maximum 120 jours par an en courte durée, et la commune peut avoir abaissé ce plafond à 90 jours. "
                 f"Ce plafond concerne la résidence principale : une résidence secondaire n'y est pas soumise, mais ses démarches sont différentes (voir le changement d'usage). Nous vérifions auprès {de_mairie} ce qui s'applique à votre logement.")
        if s in PETITE_COURONNE:
            usage = ("Pas pour votre résidence principale louée dans la limite annuelle. Pour un autre logement (résidence secondaire), oui : "
                     f"dans {PETITE_COURONNE[s]}, la location courte durée demande une autorisation de changement d'usage, dont les conditions dépendent {de_mairie}. "
                     "Nous vous accompagnons dans la démarche avant la mise en ligne.")
        else:
            usage = ("Pas pour votre résidence principale louée dans la limite annuelle. Pour une résidence secondaire, cela dépend de la commune : "
                     f"elle peut soumettre la location courte durée à une autorisation de changement d'usage. Nous vérifions auprès {de_mairie} ce qui s'applique avant la mise en ligne.")
    enreg = ("Oui. À Paris, le logement doit être enregistré auprès de la Ville et le numéro d'enregistrement doit apparaître dans l'annonce. Nous vous aidons à faire la démarche avant la mise en ligne." if paris else
             "Oui, en règle générale. Depuis la loi Le Meur, un meublé de tourisme doit être enregistré auprès de sa commune et l'annonce doit afficher le numéro d'enregistrement (obligation généralisée à toutes les communes en 2026). "
             "Nous vérifions avec vous la démarche qui s'applique à votre logement avant la mise en ligne.")
    return [
        (f"Faut-il un numéro d'enregistrement pour louer {at} ?", enreg),
        (f"Combien de jours puis-je louer ma résidence principale {at} ?", jours),
        (f"Ai-je besoin d'une attestation de changement d'usage {at} ?", usage),
        (f"Quelle période rapporte le plus {at} ?",
         f"{PERIOD[c['slug']]} {CALM[c['slug']]} Les dates précises changent chaque année : nous ajustons vos tarifs au fil de la saison pour suivre la demande."),
        (f"Combien peut rapporter mon logement {at} ?",
         "Cela dépend de la surface, du type de bien, de l'étage et de la saison. Le simulateur donne une fourchette indicative : choisissez la zone la plus proche de votre logement, puis nous affinons ensemble lors d'un premier échange."),
    ]

def faq_html(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def facts_html(facts):
    if not facts:
        return ""
    return '<ul class="facts reveal">' + "".join(
        f'<li><strong>{e(v)}</strong><span>{e(l)}</span></li>' for v, l in facts) + '</ul>'

def src_links(src):
    out = []
    for n, u in src:
        out.append(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' if u else e(n))
    return " · ".join(out)

def figs_html(key, title=None):
    """Chiffres + sources pour une page (clé « zone » ou « zone/ville »)."""
    f = FIGS.get(key)
    if not f:
        return ""
    t = f'<h3 class="figs-title">{e(title)}</h3>' if title else ""
    note = (" Ce sont des estimations de plateformes d'analyse : les méthodes et les périodes varient d'un site à l'autre, "
            "à lire comme des ordres de grandeur et non comme une promesse de revenus.") if title else ""
    return ('<div class="figs reveal">' + t + facts_html(f["items"]).replace(' reveal', '')
            + f'<p class="faq-src">Sources : {src_links(f["src"])}.{note}</p></div>')

def biens_cards(key):
    b = BIENS.get(key)
    if not b:
        return ""
    return '<div class="biens-list">' + "".join(f'<div class="bien"><h3>{e(t)}</h3><p>{e(p)}</p></div>' for t, p in b["types"]) + '</div>'

def biens_html(key):
    b = BIENS.get(key)
    if not b:
        return ""
    plus = "".join(f'<li><strong>{e(a)}</strong> {e(x)}</li>' for a, x in b["plus"])
    return f'<div class="cp-card cp-plus reveal"><h3>Ce qui fait la différence</h3><ul>{plus}</ul></div>'

def market_html():
    f = MARKET_IDF
    return ('<div class="market"><h2>Le marché en Île-de-France</h2>'
            '<p class="section-intro">Quelques repères sur la location courte durée dans la région.</p>'
            + facts_html(f["items"]).replace(' reveal', '')
            + f'<p class="faq-src">Sources : {src_links(f["src"])}.</p></div>')

def more_zones(d, zroot, city_items, city_title, current=None):
    others = "".join(f'<li><a href="{zroot}{o}/index.html">{e(BY[o]["name"])}</a></li>' for o in ORDER if o != d["slug"])
    return (f'<div class="more-zones"><h3>{city_title}</h3><ul class="chips">{city_items}</ul>'
            f'<h3>Autres zones d\'intervention</h3><ul class="chips">{others}</ul></div>')

PETITE_COURONNE = {"hauts-de-seine": "les Hauts-de-Seine", "seine-saint-denis": "la Seine-Saint-Denis", "val-de-marne": "le Val-de-Marne"}
MAIRIE = {"cergy-pontoise": "les mairies de Cergy et de Pontoise", "courbevoie-puteaux": "les mairies de Courbevoie et de Puteaux", "val-d-europe": "les mairies de Chessy et des communes voisines",
          "saint-ouen": "la mairie de Saint-Ouen-sur-Seine"}

def rule_note(d, c, at, of):
    """Rappel court des règles, adapté au lieu (pas de règle locale inventée : on dit ce qui dépend de la mairie)."""
    s = d["slug"]
    mairie = MAIRIE.get(c["slug"]) or f"la mairie {of}"
    if s == "paris":
        return ("À Paris, la location courte durée est encadrée : le logement doit être enregistré auprès de la Ville, une résidence principale se loue au maximum 90 jours par an (limite appliquée à Paris depuis le 1er janvier 2025) "
                "et une résidence secondaire demande une autorisation de changement d'usage. Nous vous accompagnons dans la démarche avant la mise en ligne.")
    if s in PETITE_COURONNE:
        return (f"Dans {PETITE_COURONNE[s]}, louer en courte durée un logement qui n'est pas votre résidence principale demande une autorisation de changement d'usage, "
                f"et une résidence principale se loue au maximum 120 jours par an (90 si la commune l'a décidé). Le meublé doit aussi être enregistré auprès de la commune : nous vérifions auprès {'des ' + mairie[4:] if mairie.startswith('les ') else 'de ' + mairie} "
                "et vous accompagnons dans la démarche avant la mise en ligne.")
    return (f"{cap(at)}, le meublé doit être enregistré auprès de la commune, et le plafond de nuitées (120 jours par an pour une résidence principale, 90 si la commune l'a décidé) dépend {'des ' + mairie[4:] if mairie.startswith('les ') else 'de ' + mairie}. "
            "Nous vérifions ce qui s'applique avant la mise en ligne et vous accompagnons dans la démarche. Le règlement de copropriété peut aussi interdire la location courte durée.")

def rule_html(d, c, at, of):
    return (f'<div class="rule reveal"><strong>Côté règles</strong><p>{e(rule_note(d, c, at, of))}</p>{sources_line()}</div>')

def who_html(who):
    return '<ul class="who">' + "".join(f'<li><strong>{e(a)}</strong> {e(b)}</li>' for a, b in who) + '</ul>'

def services_html():
    return '<ul class="zsvc">' + "".join(f"<li>{e(x)}</li>" for x in SERVICES) + '</ul>'

# ---------- hub ----------
def build_hub():
    slides = []
    for s in ORDER:
        d = BY[s]
        names = [c["short"] for c in d["cities"]]
        cap = ", ".join(names[:3]) + ("…" if len(names) > 3 else "")
        slides.append(dict(name=d["name"], caption=cap, href=f'{s}/index.html', card=f'img/deps/{s}-card.webp?v=5', alt=ALT[s]))
    fallback = "".join(f'<a href="{x["href"]}"><img src="{x["card"]}" alt="{e(x["alt"])}" loading="lazy" width="800" height="1000"><span>{e(x["name"])}</span></a>' for x in slides)
    grid = "".join(
        f'<li><a href="{s}/index.html"><span class="dep-name">{e(BY[s]["name"])}</span>'
        f'<span class="dep-cities">{e(", ".join(c["short"] for c in BY[s]["cities"][:4]))}…</span></a></li>' for s in ORDER)
    title = "Zones d'intervention en Île-de-France | Haveo"
    desc = "Haveo intervient à Paris et dans toute l'Île-de-France. Choisissez votre ville et estimez vos revenus en location courte durée."
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "Zones d'intervention Haveo",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": BY[s]["name"], "url": f"{SITE_URL}/zones/{s}/"} for i, s in enumerate(ORDER)]}]
    page = head(title, desc, "", "zones/", ld) + f"""<body class="hub">
{nav("../", "")}
<main id="contenu">
<section class="zc" id="zc" tabindex="0" role="region" aria-roledescription="carrousel" aria-label="Zones couvertes par Haveo">
  <div class="zc-glow" aria-hidden="true"></div>
  <canvas class="zc-canvas" aria-hidden="true"></canvas>
  <div class="zc-fallback">{fallback}</div>
  <div class="zc-head"><div class="container">
    <h1>Où intervient Haveo ?</h1>
    <p>Paris et toute l'Île-de-France. Faites glisser, puis choisissez votre zone.</p>
  </div></div>
  <div class="zc-bottom"><div class="container">
    <div class="zc-copy" aria-live="polite">
      <span class="zc-k"></span><p class="zc-t" role="presentation"></p><p class="zc-c"></p>
      <a class="zc-link" href="#">Découvrir la zone <span aria-hidden="true">→</span></a>
    </div>
    <div class="zc-ctl">
      <span class="zc-count"></span>
      <span class="zc-bar" aria-hidden="true"><span></span></span>
      <div class="zc-btns">
        <button type="button" class="zc-btn zc-prev" aria-label="Zone précédente"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>
        <button type="button" class="zc-btn zc-next" aria-label="Zone suivante"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>
      </div>
    </div>
  </div></div>
</section>
<script type="application/json" id="zc-data">{json.dumps(slides, ensure_ascii=False)}</script>
<section class="hub-list">
  <div class="container">
    {market_html()}
    <h2>Toutes les zones</h2>
    <p class="section-intro">Choisissez votre zone pour voir les villes et quartiers où Haveo vous accompagne.</p>
    <ul class="dep-grid">{grid}</ul>
    <div class="hub-note"><span>Votre commune n'est pas dans la liste ?</span><a class="btn btn-outline-white" href="../index.html#audit">Parlons-en</a></div>
  </div>
</section>
</main>
""" + footer("../", "")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

# ---------- zone (ex-département) ----------
def build_dep(d):
    s = d["slug"]; zroot = "../"; site = "../../"
    cities = d["cities"]
    steps = "".join(
        f'<div class="step reveal reveal-delay-{i}"><span class="step-n">0{i+1}</span><h3>{e(t)}</h3><p>{e(p)}</p></div>'
        for i, (t, p) in enumerate([d["s1"], d["s2"], d["s3"]]))
    faq_items = dep_faq(d)
    rows = ""
    for i, c in enumerate(cities):
        img = city_img(d, c)
        vis = (f'<img src="../{img}" alt="{e(c["name"])}" loading="lazy" width="2000" height="1333">' if img else
               f'<div class="ph"><span class="ph-tag">Image à ajouter</span><span class="ph-name">{e(c["name"])}</span>'
               f'<span class="ph-file">zones/img/villes/{s}-{c["slug"]}.webp</span></div>')
        side = "cr--text-left" if i % 2 == 0 else "cr--text-right"   # 1re ville : texte à gauche, image à droite
        href = f'{c["slug"]}.html'
        rows += f"""<article class="cr {side} reveal">
  <a class="cr-visual" href="{href}" aria-label="Découvrir {e(c['name'])}">{vis}</a>
  <div class="cr-text">
    <span class="cr-n">{i+1:02d} / {len(cities):02d}</span>
    <h3><a href="{href}">{e(c['name'])}</a></h3>
    <p class="cr-blurb">{e(c['blurb'])}</p>
    <a class="cr-more" href="{href}">Découvrir {e(c['short'])} <span aria-hidden="true">→</span></a>
  </div>
</article>
"""
    title = "Conciergerie Airbnb à Paris : location courte durée | Haveo" if s == "paris" else f"Conciergerie Airbnb {loc(d)} | Haveo"
    desc = DEP_DESC.get(s, d["meta"])
    items = [("Accueil", ""), ("Zones d'intervention", "zones/"), (d["name"], f"zones/{s}/")]
    ld = [breadcrumb_ld(items), faq_ld(faq_items),
          {"@context": "https://schema.org", "@type": "Service", "name": f"Conciergerie Airbnb {loc(d)}",
           "provider": {"@type": "Organization", "name": "Haveo Conciergerie", "url": SITE_URL},
           "areaServed": {"@type": "AdministrativeArea", "name": d["name"]}, "description": desc}]
    eyebrow = "Paris" if s == "paris" else "Île-de-France"
    page = head(title, desc, zroot, f"zones/{s}/", ld) + f"""<body>
{nav(site, zroot)}
{hero(eyebrow, d['name'], f"../img/deps/{s}.webp?v=4", ALT[s])}
<main id="contenu" class="zh-panel">
  <div class="zh-grip" aria-hidden="true"></div>
  <div class="container">{crumbs([("Accueil", site + "index.html"), ("Zones d'intervention", zroot + "index.html"), (d['name'], None)])}</div>
  <section class="z-intro container">
    <h2 class="reveal">{e(d['tag'])}</h2>
    <p class="section-intro reveal">{e(d['intro'])}</p>
    <div class="z-cta reveal">{btns(site)}</div>
    {figs_html(s)}
  </section>
  <section class="z-steps container"><div class="steps">{steps}</div></section>
  <section class="z-cities">
    <div class="container">
      <span class="section-label reveal">{e(d['cities_label'])}</span>
      <h2 class="reveal">{e(d['cities_title'])}</h2>
      {rows}
    </div>
  </section>
  <section class="z-faq container">
    <h2 class="reveal">Vos questions sur la location courte durée {e(loc(d))}</h2>
    <div class="faq reveal">{faq_html(faq_items)}</div>
    {sources_line() if s == "paris" else ""}
  </section>
  <section class="cta-band cta-band--more">
    <div class="container">
      <h2>Votre logement est {e(loc(d))} ? Parlons-en.</h2>
      <p>Estimez vos revenus avec le simulateur, puis échangeons sur votre logement, sans engagement.</p>
      <div class="z-cta">{btns(site, "btn btn-coral", "btn btn-outline-white")}</div>
      {more_zones(d, zroot, "".join(f'<li><a href="{c["slug"]}.html">{e(c["short"])}</a></li>' for c in cities), e(d["cities_title"]))}
    </div>
  </section>
{footer(site, zroot)}"""
    page = page.replace('  </section>\n<footer class="footer"', '  </section>\n</main>\n<footer class="footer"')
    os.makedirs(os.path.join(OUT, s), exist_ok=True)
    open(os.path.join(OUT, s, "index.html"), "w", encoding="utf-8").write(page)

# ---------- ville / quartier ----------
def build_city(d, i):
    c = d["cities"][i]; s = d["slug"]; zroot = "../"; site = "../../"
    paris = s == "paris"
    at, of = at_of(d, c)
    img = city_img(d, c)
    spots = "".join(f"<li>{e(p)}</li>" for p in c["spots"])
    sibs = "".join(f'<li><a href="{x["slug"]}.html">{e(x["short"])}</a></li>' for j, x in enumerate(d["cities"]) if j != i)
    others = "".join(f'<li><a href="{zroot}{o}/index.html">{e(BY[o]["name"])}</a></li>' for o in ORDER if o != s)
    faq_items = city_faq(d, c)
    title = TITRE_VILLE.get(c["slug"]) or f"Conciergerie Airbnb à {c['name']} | Haveo"
    desc = city_desc(d, c)
    svc_name = title.replace(" | Haveo", "")
    items = [("Accueil", ""), ("Zones d'intervention", "zones/"), (d["name"], f"zones/{s}/"), (c["name"], f"zones/{s}/{c['slug']}.html")]
    ld = [breadcrumb_ld(items), faq_ld(faq_items),
          {"@context": "https://schema.org", "@type": "Service", "name": svc_name,
           "provider": {"@type": "Organization", "name": "Haveo Conciergerie", "url": SITE_URL},
           "areaServed": {"@type": "Place", "name": c["name"]}, "description": desc}]
    sib_title = "Autres quartiers où Haveo intervient" if paris else f"Haveo intervient aussi {('à' if paris else 'à')} proximité"
    page = head(title, desc, zroot, f"zones/{s}/{c['slug']}.html", ld) + f"""<body>
{nav(site, zroot)}
{hero(d['name'], c['name'], f"../{img}" if img else None, c['name'])}
<main id="contenu" class="zh-panel">
  <div class="zh-grip" aria-hidden="true"></div>
  <div class="container">{crumbs([("Accueil", site + "index.html"), ("Zones d'intervention", zroot + "index.html"), (d['name'], "index.html"), (c['name'], None)])}</div>
  <section class="z-intro container">
    <h2 class="reveal">{e(c['tag'])}</h2>
    <p class="section-intro reveal">{e(c['intro'])}</p>
    <div class="z-cta reveal">{btns(site)}</div>
    {rule_html(d, c, at, of)}
    {figs_html(s + '/' + c['slug'], 'La location courte durée ' + at + ' en chiffres')}
  </section>
  <section class="cp-who container">
    <h2 class="reveal">Qui vient séjourner {e(at)} ?</h2>
    <div class="reveal">{who_html(c['who'])}</div>
  </section>
  <section class="cp container">
    <div class="cp-text reveal">
      <h2>Quels logements fonctionnent bien ?</h2>
      <p>{e(c['biens'])}</p>
      {biens_cards(s + '/' + c['slug'])}
    </div>
    <aside class="cp-side reveal reveal-delay-1">
      <div class="cp-card">
        <h3>À voir autour {e(of)}</h3>
        <ul>{spots}</ul>
      </div>
      {biens_html(s + '/' + c['slug'])}
    </aside>
  </section>
  <section class="z-faq container">
    <h2 class="reveal">Vos questions sur la location courte durée {e(at)}</h2>
    <div class="faq reveal">{faq_html(faq_items)}</div>
  </section>
  <section class="cta-band cta-band--more">
    <div class="container">
      <h2>Votre logement est {e(at)} ? Parlons-en.</h2>
      <p>Estimez vos revenus avec le simulateur, puis échangeons sur votre logement, sans engagement.</p>
      <div class="z-cta">{btns(site, "btn btn-coral", "btn btn-outline-white")}</div>
      <div class="more-zones">
        <h3>{sib_title}</h3>
        <ul class="chips">{sibs}<li><a href="index.html">{'Tous les quartiers d\'intervention' if paris else 'Toutes les villes de la zone'}</a></li></ul>
        <h3>Autres zones d'intervention</h3>
        <ul class="chips">{others}</ul>
      </div>
    </div>
  </section>
{footer(site, zroot, PHOTO_NOTES.get((d['slug'], c['slug']), ''))}"""
    page = page.replace('  </section>\n<footer class="footer"', '  </section>\n</main>\n<footer class="footer"')
    open(os.path.join(OUT, s, f"{c['slug']}.html"), "w", encoding="utf-8").write(page)

if __name__ == "__main__":
    build_hub()
    n = 1
    for d in DEPS:
        build_dep(d); n += 1
        for i in range(len(d["cities"])):
            build_city(d, i); n += 1
    print("pages générées :", n)
