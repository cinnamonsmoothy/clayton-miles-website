"""Combine authored editorial copy with stable page IDs, assets and link targets."""
import json
from pathlib import Path
from engineering_specialism_editorial import COPY

ROOT = Path(__file__).resolve().parent
KEYWORDS = json.loads((ROOT / 'engineering_specialism_keywords.json').read_text(encoding='utf-8'))
STRUCTURE = json.loads((ROOT / 'engineering_specialism_structure.json').read_text(encoding='utf-8'))


def build_configs():
    expected = {record['slug'] for record in KEYWORDS}
    if set(COPY) != expected or set(STRUCTURE) != expected:
        raise ValueError('Each specialist URL needs one complete, individually authored page')
    configs = {}
    for record in KEYWORDS:
        slug = record['slug']
        structure, copy = STRUCTURE[slug], COPY[slug]
        config = {key: value for key, value in structure.items() if key not in ('role_keys', 'related_links', 'industry_links')}
        config.update(copy)
        if len(copy['roles']) != len(structure['role_keys']):
            raise ValueError('Preserve role anchors for ' + slug)
        if len(copy['related_copy']) != len(structure['related_links']):
            raise ValueError('Preserve related service links for ' + slug)
        if len(copy['industries']) < len(structure['industry_links']):
            raise ValueError('Preserve existing industry link targets for ' + slug)
        config['roles'] = [(key, title, symbol, items) for (key, symbol), (title, items) in zip(structure['role_keys'], copy['roles'])]
        config['related'] = [(url, title, symbol, text) for (url, title, symbol), text in zip(structure['related_links'], copy['related_copy'])]
        industry_links = structure['industry_links'] + [('warehouse', '#roles')] * (len(copy['industries']) - len(structure['industry_links']))
        config['industries'] = [(title, symbol, url, text) for (symbol, url), (title, text) in zip(industry_links, copy['industries'])]
        config['cta'] = 'Discuss your vacancy'
        config['mid_cta_href'] = '/contact.html?type=hire&amp;sector=engineering&amp;specialism=' + slug.removesuffix('-recruitment')
        config['mid_cta_label'] = copy['mid_cta_label']
        config['show_support'] = False
        configs[slug] = config
    return configs


SPECIALISMS = build_configs()
