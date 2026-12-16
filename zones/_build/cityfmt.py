# -*- coding: utf-8 -*-
def C(slug, name, short, tag, blurb, intro, who, biens, spots, facts, faq=None):
    """Une ville / un quartier. who = [(accroche en gras, suite)], facts = [(valeur, libellé)], faq = [(question, réponse)]."""
    return dict(slug=slug, name=name, short=short, tag=tag, blurb=blurb, intro=intro, who=who,
                biens=biens, spots=spots, facts=facts, faq=faq or [])
