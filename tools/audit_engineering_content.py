"""Audit the authored pages, their keyword targets and preserved interface.

Run after build_brief_pages.py. Baseline was captured before the editorial rewrite.
Shared navigation, trust-strip copy and map instructions are intentionally excluded
from editorial similarity metrics. This is not a ranking or indexing assessment.
"""
from collections import Counter, defaultdict
from html import unescape
from itertools import combinations
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

from engineering_specialism_content import KEYWORDS, SPECIALISMS
from engineering_specialism_editorial import COPY

ROOT = Path(__file__).resolve().parents[1]


def clean(value):
    return ' '.join(unescape(re.sub('<[^>]+>', ' ', value)).split())


def sentences(paragraphs):
    return [sentence for paragraph in paragraphs
            for sentence in re.split(r'(?<=[.!?])\s+', clean(paragraph))
            if len(sentence.split()) >= 8]


def duplication(pages):
    sentence_owners, paragraph_owners = defaultdict(set), defaultdict(set)
    within = {}
    for slug, paragraphs in pages.items():
        useful = [p for p in paragraphs if not p.startswith(('Hover, focus or tap', 'Explore our UK locations hub'))]
        lines = sentences(useful)
        repeated = [line for line, count in Counter(lines).items() if count > 1]
        if repeated:
            within[slug] = repeated
        for line in lines:
            sentence_owners[line].add(slug)
        for paragraph in useful:
            if len(paragraph.split()) >= 8:
                paragraph_owners[paragraph].add(slug)
    return {
        'within_page_repeated_sentences': within,
        'cross_page_repeated_sentences': {text: sorted(owners) for text, owners in sentence_owners.items() if len(owners) > 1},
        'cross_page_repeated_paragraphs': {text: sorted(owners) for text, owners in paragraph_owners.items() if len(owners) > 1}
    }


def shingles(text, size=5):
    words = re.findall(r'[a-z0-9]+', clean(text).lower())
    return {tuple(words[i:i + size]) for i in range(len(words) - size + 1)}


def audit():
    baseline = json.loads((ROOT / 'docs/seo/engineering-specialists-before.json').read_text(encoding='utf-8'))
    paragraphs, current = {}, {}
    for record in KEYWORDS:
        slug = record['slug']
        source = (ROOT / 'pages' / (slug + '.html')).read_text(encoding='utf-8')
        main = source[source.index('<main>'):source.index('</main>')]
        editorial = COPY[slug]
        for key, pattern in {
            'hrefs': r'href="([^"]+)"', 'ids': r'\bid="([^"]+)"',
            'sections': r'<section\b[^>]*class="([^"]+)"',
            'scripts': r'<script\b[^>]*src="([^"]+)"',
            'styles': r'<link rel="stylesheet" href="([^"]+)"'
        }.items():
            found = re.findall(pattern, source)
            if key == 'scripts':
                assert found.count('/scripts/mobile-map-picker.js') == 1, slug
                found = [script for script in found if script != '/scripts/mobile-map-picker.js']
            if key == 'hrefs':
                found = sorted(set(found))
            elif key == 'ids':
                found = sorted(found)
                assert len(found) == len(set(found)), (slug, 'duplicate ID')
            assert found == baseline[slug][key], (slug, 'changed ' + key)
        assert len(re.findall(r'<h1\b', main)) == 1, slug
        assert len(re.findall(r'<details>', main)) == len(editorial['faqs']) == 10, slug
        assert len(editorial['industries']) == (8 if slug == 'hvac-recruitment' else 6), slug
        roles = SPECIALISMS[slug]['rotating_roles']
        assert len(roles) >= 3 and roles[0] == SPECIALISMS[slug]['people'], slug
        assert 'data-rotating-roles="' + '|'.join(roles).replace('&', '&amp;') + '"' in source, slug
        assert '>' + roles[0].replace('&', '&amp;') + '</span>' in source, slug
        assert editorial['mid_cta_label'] in source, slug
        assert f'<link rel="canonical" href="https://claytonmiles.co.uk/{slug}">' in source, slug
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S):
            json.loads(raw)
        text = clean(main).lower()
        missing = [term for term in record['keywords'] if term.lower() not in text]
        assert not missing, (slug, 'missing keywords', missing)
        for acronym in ('HVAC', 'CNC', 'BMS', 'HSE', 'SHEQ', 'MEP', 'CAFM', 'NEBOSH'):
            assert not re.search(r'\b' + acronym.capitalize() + r'\b', clean(main)), (slug, 'acronym case', acronym)
        paragraphs[slug] = [clean(p) for p in re.findall(r'<p\b[^>]*>(.*?)</p>', main, re.S)]
        current[slug] = {
            'primary_keyword': record['keywords'][0],
            'keywords_present': len(record['keywords']),
            'faqs': len(editorial['faqs']),
            'industry_groups': len(editorial['industries']),
            'role_positions': sum(len(items) for title, items in editorial['roles']),
            'description_characters': len(editorial['description']),
            'links_anchors_assets_components_preserved': True,
            'headings': [clean(editorial[key]) for key in ('intro_title', 'role_heading', 'comparison_heading', 'industry_heading', 'process_heading', 'coverage_heading')]
        }
    before = duplication({slug: data['paragraphs'] for slug, data in baseline.items()})
    after = duplication(paragraphs)
    assert not after['within_page_repeated_sentences'], after['within_page_repeated_sentences']
    assert not after['cross_page_repeated_sentences'], after['cross_page_repeated_sentences']
    assert not after['cross_page_repeated_paragraphs'], after['cross_page_repeated_paragraphs']
    # Shared card labels identify destinations and are deliberately stable. The
    # editorial section headings, descriptions and FAQ questions must be distinct.
    headings = [heading for data in current.values() for heading in data['headings']]
    assert len(headings) == len(set(headings)), 'Repeated editorial section headings'
    descriptions = [copy['description'] for copy in COPY.values()]
    assert len(descriptions) == len(set(descriptions)), 'Repeated meta descriptions'
    questions = [question for copy in COPY.values() for question, answer in copy['faqs']]
    assert len(questions) == len(set(questions)), 'Repeated FAQ questions'
    page_shingles = {slug: shingles(' '.join(values)) for slug, values in paragraphs.items()}
    pairs = []
    for left, right in combinations(page_shingles, 2):
        first, second = page_shingles[left], page_shingles[right]
        pairs.append({'pages': [left, right], 'shared_five_word_sequence_jaccard': round(len(first & second) / len(first | second), 4)})
    pairs.sort(key=lambda value: -value['shared_five_word_sequence_jaccard'])
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    root = ET.fromstring((ROOT / 'sitemap.xml').read_text(encoding='utf-8'))
    urls = [item.text for item in root.findall('s:url/s:loc', ns)]
    assert len(urls) == len(set(urls))
    for slug in SPECIALISMS:
        assert 'https://claytonmiles.co.uk/' + slug in urls
    output = {
        'scope': '11 engineering specialist pages; main-content paragraphs; sentences of at least eight words',
        'excluded_shared_copy': ['Region-control instructions', 'UK locations navigation links', 'Trust strip and interface labels'],
        'before': before, 'after': after, 'pages': current,
        'pairwise_comparisons': len(pairs), 'pairs_by_five_word_overlap': pairs,
        'limitation': 'Editorial overlap checks do not prove rankings, indexing or absence of live search cannibalisation.'
    }
    target = ROOT / 'docs/seo/engineering-specialists-audit.json'
    target.write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print('PASS: 11 pages; all keyword targets; 110 unique FAQs; 66 unique editorial section headings.')
    print('PASS: every existing link, anchor, script, stylesheet and section component preserved.')
    print('BEFORE:', len(before['cross_page_repeated_sentences']), 'shared sentences;', len(before['cross_page_repeated_paragraphs']), 'shared paragraphs;', len(before['within_page_repeated_sentences']), 'pages with internal repetition.')
    print('AFTER: no duplicate editorial paragraphs or sentences of eight or more words within or across pages.')
    print('Checked all', len(pairs), 'page pairs. Highest five-word overlap:', pairs[0])
    return output


if __name__ == '__main__':
    audit()
