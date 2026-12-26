"""The website's permanent addresses (the user's requests, 2026-12-25).

Every public page's address, from its first release on: the page can't be removed or renamed. (A developer tool's,
*.dev.html, is never released, so its name is free until it is made public. What a page says may change.)

And those printed in a publication, which must show the same for ever. A page says so itself, in its <head>, a line for each:

    <meta name="permanent-address" content="snttc.html?build=311ab5c&amp;interpretation=ba6fede">

Once released, such a line can't be taken away, its page can't be removed or renamed, and the build (Löf's criteria) and the
interpretation (the group's reading of them) it names must be there and say what they said, to the letter. A correction, even
of a typo, is a new build or interpretation. (Comments and line breaks in the code may change; the page's buttons and look
aren't checked.) The release runs these tests first and publishes nothing if one fails. Run from golgi's folder:
python3 -m unittest discover -s tests -t ."""
import html
import re
import subprocess
import unittest
import unittest.mock
from pathlib import Path
from urllib.parse import parse_qs

FOLDER = Path(__file__).parent.parent
MARK = re.compile(r'<meta name="permanent-address" content="([^"]*)">\n?')
NUMBER = {'build': r'[0-9a-f]{7}', 'interpretation': r'[0-9a-f]{7}'}
# Marked and released before the user said so, so free to change again (the user's decision, 2026-12-25: they say when one is
# frozen). Never add one that is in a publication, nor any without the user's word; one marked again is taken out of here
GIVEN_UP = {'snttc.html?build=2', 'snttc.html?build=311ab5c&interpretation=ba6fede'}


def marked(text):
    # The addresses a page is marked with (one in a comment, as the example is, is none)
    return {html.unescape(address) for address in MARK.findall(re.sub(r'<!--.*?-->', '', text, flags=re.S))}


def named(address):
    # A marked address' page, and what it names: {'build': …, 'interpretation': …}
    page, _, query = address.partition('?')
    return page, {name: values[0] for name, values in parse_qs(query, keep_blank_values=True).items()}


def plain(code):
    # The code without its comments and the spaces between its parts, its texts to the letter
    parts = re.findall(r'"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`|//[^\n]*|/\*.*?\*/|\s+|.', code, flags=re.S)
    return ''.join(part for part in parts if not part.startswith(('//', '/*')) and part.strip())


def numbers(text, kind):
    # The builds or the interpretations a page has
    return re.findall(rf'^  {kind}: "([^"]*)",$', text, flags=re.M)


def based(text, number):
    # An interpretation and those it is made from
    chain = [number]
    while True:
        base = re.search(rf'^  interpretation: "{re.escape(chain[-1])}",\n  from: "([^"]*)"', text, flags=re.M)
        if not base or base[1] in chain:
            return chain
        chain.append(base[1])


# What the builds share: their own words for the page's texts, and the note on children, each language's
SHARED = {'the texts the builds share (ENGLISH_STRINGS)': r'^const ENGLISH_STRINGS = .*?^\} \};',
          'the note on children (childNote)': r'\bchildNote: "[^"]*"'}


def said(text, names):
    # What an address shows: {what it is: its text}, a part not found an empty one
    parts = {}
    if 'build' in names:
        parts[f'build {names["build"]}'] = rf'^  build: "{re.escape(names["build"])}",\n.*?^\}}(?=, \{{$|\];$)'
        parts.update(SHARED)
    if 'interpretation' in names:
        for number in based(text, names['interpretation']):
            parts[f'interpretation {number}'] = rf'^  interpretation: "{re.escape(number)}",\n.*?^\}}(?=, \{{$|\];$)'
    found = {what: ' '.join(plain(part) for part in re.findall(pattern, text, flags=re.M | re.S)) for what, pattern in parts.items()}
    return {what: part for what, part in found.items() if part or what not in SHARED}   # (sttc.html shares none)


def problems(now, before):
    # What is wrong with the pages as they are now ({name: text}), given how they were last released
    found = [f'{name} is a public page, so its address is permanent: put it back under that name'
             for name in sorted(before) if name not in now]
    for name, text in before.items():
        for address in sorted(marked(text) - GIVEN_UP):
            if address not in marked(now.get(name, '')):
                found.append(f'{address} is permanent: its page or its permanent-address line in {name} is gone')
            elif address:
                new = said(now[name], named(address)[1])
                found += [f'{address} is permanent: {what} changed or is gone; put it back, and make the change in a new one'
                          for what, old in said(text, named(address)[1]).items() if new.get(what) != old]
    for name, text in now.items():
        for address in sorted(marked(text)):
            page, names = named(address)
            missing = [what for what, part in said(text, names).items() if not part]
            if address in GIVEN_UP:
                found.append(f'{address}: marked, but in GIVEN_UP, so nothing would protect it: take it out of there')
            elif page != name:
                found.append(f'{address}: marked in {name}, not in its own page')
            elif set(names) - {'build', 'interpretation'}:
                found.append(f'{address}: only a build and an interpretation can be checked')
            elif missing:
                found.append(f'{address}: not found in {name}, so it can\'t be kept as it is: ' + ', '.join(missing))
    return found


def git(*arguments):
    return subprocess.run(['git', '-C', str(FOLDER), *arguments], capture_output=True, text=True, check=True).stdout


class Permanent(unittest.TestCase):

    def setUp(self):
        self.text = (FOLDER / 'snttc.html').read_text(encoding='utf-8')

    def test_every_permanent_address_still_shows_the_same(self):
        now = {path.name: path.read_text(encoding='utf-8') for path in FOLDER.glob('*.html')}
        for commit in ('origin/main', 'HEAD'):
            names = [name for name in git('ls-tree', '--name-only', commit).splitlines() if name.endswith('.html')]
            self.assertTrue(names)
            before = {name: git('show', f'{commit}:{name}') for name in names}
            self.assertEqual(problems(now, before), [])

    def test_each_interpretation_is_of_a_build(self):
        # (INTERPRETED; a marked address with an interpretation of another build would show none of its notes)
        listed = re.search(r'^const INTERPRETED = \{(.*?)\};', self.text, flags=re.M | re.S)[1]
        of = {number: build for number, build in re.findall(r'"?(\w+)"?: "(\w+)"', listed)}
        self.assertEqual(set(of), set(numbers(self.text, 'interpretation')))
        self.assertLessEqual(set(of.values()), set(numbers(self.text, 'build')))
        for address in marked(self.text):
            names = named(address)[1]
            if 'interpretation' in names:
                self.assertEqual(names.get('build'), of[names['interpretation']], address)

    def test_the_pages_numbers(self):
        for kind, pattern in (('build', r'^  build: '), ('interpretation', r'^  interpretation: "')):
            found = numbers(self.text, kind)
            self.assertTrue(found)
            self.assertEqual(len(found), len(re.findall(pattern, self.text, flags=re.M)))
            self.assertEqual(len(found), len(set(found)))
            for number in found:
                self.assertRegex(number, f'^{NUMBER[kind]}$')
                for what, part in said(self.text, {kind: number}).items():
                    self.assertTrue(part, what)

    def test_one_given_up_is_free_until_marked_again(self):
        address = 'snttc.html?build=311ab5c&interpretation=ba6fede'
        page = MARK.sub('', self.text)
        released = page.replace('<title', f'<meta name="permanent-address" content="{html.escape(address)}">\n<title', 1)
        self.assertEqual(problems({'snttc.html': page.replace('Oskyddad patient', 'Oskyddad person')}, {'snttc.html': released}), [])
        self.assertTrue(problems({'snttc.html': released}, {}))

    def test_the_transport_criterias_numbers(self):
        # (as above, for sttc.html, which has no interpretation yet; one of its builds can be marked)
        text = (FOLDER / 'sttc.html').read_text(encoding='utf-8')
        found = numbers(text, 'build')
        self.assertTrue(found)
        self.assertEqual(len(found), len(re.findall(r'^  build: ', text, flags=re.M)))
        self.assertEqual(len(found), len(set(found)))
        self.assertFalse(set(found) & set(numbers(self.text, 'build')))
        for number in found:
            self.assertRegex(number, f'^{NUMBER["build"]}$')
            page = f'<meta name="permanent-address" content="sttc.html?build={number}">\n' + text
            now = {'sttc.html': page}
            self.assertEqual(problems(now, now), [])
            self.assertTrue(problems({'sttc.html': page.replace('>29', '≥29')}, now))

    def test_the_check_itself(self):
        # (on the page as it is: the build before the newest and the oldest interpretation marked and released)
        given_up = unittest.mock.patch(f'{__name__}.GIVEN_UP', set())
        given_up.start()
        self.addCleanup(given_up.stop)
        build, other = numbers(self.text, 'build')[1], numbers(self.text, 'build')[0]
        reading = numbers(self.text, 'interpretation')[-1]
        address = f'snttc.html?build={build}&amp;interpretation={reading}'
        mark = f'<meta name="permanent-address" content="{address}">\n'
        page = MARK.sub('', self.text).replace('<title', mark + '<title', 1)
        before = {'snttc.html': page}

        def after(old, new):
            self.assertIn(old, page)
            return problems({'snttc.html': page.replace(old, new, 1)}, before)

        def block(kind, number):
            return re.search(rf'^  {kind}: "{re.escape(number)}",\n.*?^\}}(?=, \{{$|\];$)', page, flags=re.M | re.S)[0]

        self.assertEqual(problems(before, before), [])
        # what may change: something newer added, a comment, another build's own text
        versions, readings = 'const GUIDELINE_VERSIONS = [{\n', 'const INTERPRETATIONS = [{\n'
        self.assertEqual(after(versions, versions + '  build: "0000001",\n  year: "2028",\n}, {\n'), [])
        newer = readings + f'  interpretation: "0000002",\n  from: "{reading}",\n  notes: {{ 14: {{ en: "x", sv: "y" }} }},\n}}, {{\n'
        self.assertEqual(after(readings, newer), [])
        self.assertEqual(after(f'  build: "{build}",\n', f'  build: "{build}",\n\n  // A comment "more"\n'), [])
        theirs = block('build', other)
        self.assertEqual(after(theirs, theirs.replace('Fall >5 metres', 'Fall > 5 metres')), [])
        self.assertNotEqual(theirs, theirs.replace('Fall >5 metres', 'Fall > 5 metres'))
        # what may not
        ours = block('build', build)
        for old, new in ((mark, ''), (mark, f'<!-- {mark} -->'), (f'  build: "{build}"', '  build: "0000003"'),
                         (f'  interpretation: "{reading}"', '  interpretation: "0000004"'),
                         (ours, ours.replace('Fall >5 metres', 'Fall > 5 metres')), (ours, ours.replace('year: "', 'year: "1')),
                         ('Snoring respiration alone', 'Snoring alone'), ('A low threshold is used', 'A low threshold was used'),
                         ('childNote: "Children are', 'childNote: "Children were')):
            self.assertNotEqual(old, new)
            self.assertTrue(after(old, new), new[:80])
        self.assertTrue(problems({}, before))
        # a public page without a mark: its text may change, its name not
        self.assertEqual(problems({'tool.html': 'new', 'more.html': ''}, {'tool.html': 'old'}), [])
        self.assertTrue(problems({'renamed.html': 'old'}, {'tool.html': 'old'}))
        self.assertTrue(problems({'tool.dev.html': 'old'}, {'tool.html': 'old'}))
        self.assertTrue(problems({'other.html': page}, before))
        self.assertTrue(problems({'snttc.html': page.replace(f'content="{address}"', 'content="snttc.html?build=0000005"')}, {}))
        # an interpretation made from another is frozen with it
        made = page.replace(readings, newer, 1).replace(f'interpretation={reading}">\n<title', 'interpretation=0000002">\n<title', 1)
        self.assertEqual(problems({'snttc.html': made}, {'snttc.html': made}), [])
        for old, new in (('en: "x"', 'en: "z"'), ('Snoring respiration alone', 'Snoring alone')):
            self.assertIn(old, made)
            self.assertTrue(problems({'snttc.html': made.replace(old, new, 1)}, {'snttc.html': made}), old)


if __name__ == '__main__':
    unittest.main()
