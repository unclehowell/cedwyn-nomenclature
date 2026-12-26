# One-off: add the two OCR search-result variants from the 1916 strayed-ewes notice
# (South Wales Daily News, 23 September 1916, p. 2; CE-2026-0437) to the lexicon and the two concept pages.
# Owner's identification, 26 December 2026: John Williams, Great House Farm, Llandough.
# Idempotent: safe to re-run.
import json, pathlib, sys

root = pathlib.Path('.')
lexp = root / 'public/lexicon.json'
lex = json.loads(lexp.read_text(encoding='utf-8'))

v_place = {
    'term': 'Grest Mouse Farm',
    'source': 'South Wales Daily News, 23 September 1916, p. 2, art. 010: strayed-ewes notice of John Williams, Great House Farm, Llandough, in the archive OCR “4Jotn Willings, Grest Mouse Farm, |landough” (CE-2026-0437; British Newspaper Archive search-result OCR as served)',
    'date': '23 September 1916',
    'sort': '1916-09-23',
    'url': 'https://www.britishnewspaperarchive.co.uk/search/results?exactsearch=false&retrievercountrycounts=false&datefrom=1916-01-01&dateto=1916-12-31&keywords=%22grest%20mouse%22%20llandough',
    'status': 'record (OCR; page image not seen)',
    'note': 'OCR garble of “Great House Farm”, not a form the newspaper is shown to have printed: search-result OCR only, page image paywalled and not seen. Held as an OCR search variant in quarantine, not a separate place or a canonical name. The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026); the archive’s OCR form is kept so a search for “grest mouse” finds the item.',
    'added': '2026-12-26',
}
v_person = {
    'term': 'John Willings',
    'source': 'South Wales Daily News, 23 September 1916, p. 2, art. 010: strayed-ewes notice of John Williams, Great House Farm, Llandough; the archive OCR reads “4Jotn Willings” (CE-2026-0437; British Newspaper Archive search-result OCR as served)',
    'date': '23 September 1916',
    'sort': '1916-09-23',
    'url': 'https://www.britishnewspaperarchive.co.uk/search/results?exactsearch=false&retrievercountrycounts=false&datefrom=1916-01-01&dateto=1916-12-31&keywords=%22willings%22%20llandough',
    'status': 'record (OCR; page image not seen)',
    'note': 'OCR garble of “Williams” (as served: “4Jotn Willings”), not a separate person or a form the newspaper is shown to have printed: search-result OCR only, page image paywalled and not seen. Held as an OCR search variant in quarantine. The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026).',
    'added': '2026-12-26',
}

def ensure_variant(concept_id, v, after_term):
    c = next(x for x in lex['concepts'] if x['id'] == concept_id)
    if any(x.get('term') == v['term'] for x in c['variants']):
        return False
    idx = next(i for i, x in enumerate(c['variants']) if x.get('term') == after_term)
    c['variants'].insert(idx + 1, v)
    return True

changed = False
changed |= ensure_variant('great-house-farm', v_place, 'Great llouse Farm')
changed |= ensure_variant('williams-family', v_person, 'John Williams, 53, farmer, Llandough Home Farm')
if changed:
    lex['version'] = '1.3.2'
    lex['generated'] = '2026-12-26'
    lexp.write_text(json.dumps(lex, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# great-house-farm page
p = root / 'public/c/great-house-farm/index.html'
t = p.read_text(encoding='utf-8')
if 'Grest Mouse Farm' not in t:
    li = ('<li><p class="w" data-term-skip>“Grest Mouse Farm”</p>'
          '<p class="d" data-term-skip><span class="dt">23 September 1916</span> <span class="st rec">record (OCR; page image not seen)</span></p>'
          '<p class="s prose">South Wales Daily News, 23 September 1916, p. 2, art. 010: strayed-ewes notice of John Williams, Great House Farm, Llandough, in the archive OCR “4Jotn Willings, Grest Mouse Farm, |landough” (CE-2026-0437) '
          '<a class="src" href="https://www.britishnewspaperarchive.co.uk/search/results?exactsearch=false&amp;retrievercountrycounts=false&amp;datefrom=1916-01-01&amp;dateto=1916-12-31&amp;keywords=%22grest%20mouse%22%20llandough">Source page</a></p>'
          '<p class="note prose">OCR garble of “Great House Farm”, not a form the newspaper is shown to have printed: search-result OCR only; page image paywalled and not seen. Held as an OCR search variant in quarantine, not a separate place or a canonical name. The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026).</p></li>')
    marker = 'cannot match it.</p></li>'
    assert marker in t
    t = t.replace(marker, marker + li, 1)
    t = t.replace('>52 wordings, oldest first', '>53 wordings, oldest first', 1)
    p.write_text(t, encoding='utf-8')

# williams-family page
p = root / 'public/c/williams-family/index.html'
t = p.read_text(encoding='utf-8')
if 'John Willings' not in t:
    li = ('<li><p class="w" data-term-skip>“John Willings”</p>'
          '<p class="d" data-term-skip><span class="dt">23 September 1916</span> <span class="st rec">record (OCR; page image not seen)</span></p>'
          '<p class="s prose">South Wales Daily News, 23 September 1916, p. 2, art. 010: strayed-ewes notice; the archive OCR reads “4Jotn Willings” for John Williams of Great House Farm, Llandough (CE-2026-0437) '
          '<a class="src" href="https://www.britishnewspaperarchive.co.uk/search/results?exactsearch=false&amp;retrievercountrycounts=false&amp;datefrom=1916-01-01&amp;dateto=1916-12-31&amp;keywords=%22willings%22%20llandough">Source page</a></p>'
          '<p class="note prose">OCR garble of “Williams” (as served: “4Jotn Willings”), not a separate person or a form shown to have been printed: search-result OCR only; page image paywalled and not seen. Held as an OCR search variant in quarantine. The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026).</p></li>')
    marker = '<li><p class="w" data-term-skip>“John Williams of Great House Farm”</p>'
    assert marker in t
    t = t.replace(marker, li + marker, 1)
    t = t.replace('>7 wordings, oldest first', '>8 wordings, oldest first', 1)
    p.write_text(t, encoding='utf-8')

# version and changelog
(root / '.version').write_text('1.3.2\n', encoding='utf-8')
cp = root / 'CHANGELOG.md'
c = cp.read_text(encoding='utf-8')
if '## [1.3.2]' not in c:
    entry = ('## [1.3.2] - 2026-12-26\n\n### Added\n'
             '- Two OCR search-result variants from the 1916 strayed-ewes notice (South Wales Daily News, 23 September 1916, p. 2, art. 010; CE-2026-0437; British Newspaper Archive search-result OCR as served, page image not seen): “Grest Mouse Farm” on the Tŷ Mawr (Great House) page (/c/great-house-farm/) and “John Willings” on The Williams–Buckler family page (/c/williams-family/). The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026); the archive OCR garbles both names, so each is held as an OCR search variant in quarantine, not a separate place or person and not a form shown to have been printed.\n\n'
             '### Validated\n'
             '- Tŷ Mawr (Great House) 52 → 53 wordings; The Williams–Buckler family 7 → 8 wordings. No existing wording, status or source was changed.\n\n')
    c = c.replace('# Changelog\n\n', '# Changelog\n\n' + entry, 1)
    cp.write_text(c, encoding='utf-8')

print('done')
