"""The website's permanent addresses: those printed in a publication, which can never be changed (the user's request,
2026-12-25). A page says so itself, in its <head>, a line for each address:

    <meta name="permanent-address" content="snttc.html?build=3">

Once released, such a line can't be taken away, its page can't be removed or renamed, and its build must be there and say
what it said, to the letter: its criteria, and the notes and texts it shares with other builds. A correction, even of a
typo, is a new build, with `notes`, `general` or `strings` of its own where those differ. (Comments and line breaks in the
code may change; the page's buttons and look aren't checked.) The release runs these tests first and publishes nothing if one fails. Run from golgi's folder:
python3 -m unittest discover -s tests -t ."""
import os
import re
import subprocess
import unittest
from pathlib import Path

FOLDER = Path(__file__).parent.parent
MARK = re.compile(r'<meta name="permanent-address" content="([^"]*)">')


def marked(text):
    # The addresses a page is marked with (one in a comment, as the example is, is none)
    return set(MARK.findall(re.sub(r'<!--.*?-->', '', text, flags=re.S)))


def builds(text):
    # Each build a page has, and its year (a new interpretation's, `from` another build, that one's)
    years = {}
    for build, year, base in reversed(re.findall(r'^  build: (\d+),\n  (?:year: "(\d+)"|from: (\d+))', text, flags=re.M)):
        years[build] = year or years.get(base)
    return years


def based(text, build):
    # A build and those it is made from
    chain = [build]
    while (base := re.search(rf'^  build: {chain[-1]},\n  from: (\d+)', text, flags=re.M)) and base[1] not in chain:
        chain.append(base[1])
    return chain


def plain(code):
    # The code without its comments and the spaces between its parts, its texts to the letter
    parts = re.findall(r'"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`|//[^\n]*|/\*.*?\*/|\s+|.', code, flags=re.S)
    return ''.join(part for part in parts if not part.startswith(('//', '/*')) and part.strip())


# What the builds share: the notes on the criteria, the general comments, their own words for the page's texts, and the
# note on children, each language's
SHARED = {'the notes on the criteria (CRITERIA_NOTES)': r'^const CRITERIA_NOTES = \{\n.*?^\};',
          'the general comments (GENERAL_COMMENTS)': r'^const GENERAL_COMMENTS = \{\n.*?^\};',
          'the texts the builds share (ENGLISH_STRINGS)': r'^const ENGLISH_STRINGS = .*?^\} \};',
          'the note on children (childNote)': r'\bchildNote: "[^"]*"'}


def said(text, build):
    # What a build says: {what it is: its text}, a part not found an empty one
    parts = {f'build {one}' + (' itself' if one == build else f', which build {build} is made from,'):
             rf'^  build: {one},\n.*?^\}}(?=, \{{$|\];$)' for one in based(text, build)}
    parts.update(SHARED)
    return {what: ' '.join(plain(part) for part in re.findall(pattern, text, flags=re.M | re.S)) for what, pattern in parts.items()}


def problems(now, before):
    # What is wrong with the pages as they are now ({name: text}), given how they were last released
    found = []
    for name, text in before.items():
        for address in sorted(marked(text)):
            if address not in marked(now.get(name, '')):
                found.append(f'{address} is in a publication: its page or its permanent-address line in {name} is gone')
            build = address.partition('?build=')[2]
            if build and name in now and builds(now[name]).get(build) != builds(text).get(build):
                found.append(f'{address} is in a publication: build {build} no longer opens the same year')
            elif build and name in now:
                new = said(now[name], build)
                found += [f'{address} is in a publication: {what} changed; put it back, and make the change in a new build'
                          for what, old in said(text, build).items() if new.get(what) != old]
    for name, text in now.items():
        for address in sorted(marked(text)):
            page, _, build = address.partition('?build=')
            if page != name:
                found.append(f'{address}: marked in {name}, not in its own page')
            elif build and build not in builds(text):
                found.append(f'{address}: {name} has no build {build}')
            elif build and not all(said(text, build).values()):
                found.append(f'{address}: not found in {name}, so it can\'t be kept as it is: '
                             + ', '.join(what for what, part in said(text, build).items() if not part))
            elif '?' in address and not build:
                found.append(f'{address}: only ?build= can be checked')
    return found


def git(*arguments):
    return subprocess.run(['git', '-C', str(FOLDER), *arguments], capture_output=True, text=True, check=True).stdout


class Permanent(unittest.TestCase):

    def test_every_address_in_a_publication_still_opens(self):
        now = {path.name: path.read_text(encoding='utf-8') for path in FOLDER.glob('*.html')}
        for commit in ('origin/main', 'HEAD'):
            names = [name for name in git('ls-tree', '--name-only', commit).splitlines() if name.endswith('.html')]
            self.assertTrue(names)
            before = {name: git('show', f'{commit}:{name}') for name in names}
            self.assertEqual(problems(now, before), [])

    def test_the_check_itself(self):
        # (on the page as it is, build 2 marked and released)
        text = MARK.sub('', (FOLDER / 'snttc.html').read_text(encoding='utf-8'))   # (its own marks aside)
        mark = '<meta name="permanent-address" content="snttc.html?build=2">\n'
        page = text.replace('<title', mark + '<title', 1)
        before = {'snttc.html': page}

        def after(old, new, count=1):
            self.assertIn(old, page)
            return problems({'snttc.html': page.replace(old, new, count)}, before)

        self.assertEqual(problems(before, before), [])
        newest = 'const GUIDELINE_VERSIONS = [{\n'
        self.assertEqual(after(newest, newest + '  build: 9,\n  year: "2028",\n  notes: { 14: { en: "x", sv: "y" } },\n}, {\n'), [])
        self.assertEqual(after('  build: 2,\n  year: "2024",\n', '  build: 2,\n  year: "2024",\n\n  // A comment "more"\n'), [])
        build3 = page[page.index('  build: 3,'):page.index('  build: 2,')]
        self.assertEqual(after(build3, build3.replace('high-voltage', 'high voltage')), [])   # (another build's own text)
        # (a new interpretation of build 2, then build 2 changed under it once it is itself in a publication)
        later = newest + '  build: 9,\n  from: 2,\n  notes: { 14: { en: "x", sv: "y" } },\n}, {\n'
        self.assertEqual(after(newest, later), [])
        nine = page.replace(newest, later, 1).replace('?build=2">\n<title', '?build=9">\n<title', 1)
        self.assertEqual(builds(nine)['9'], '2024')
        self.assertEqual(problems({'snttc.html': nine}, {'snttc.html': nine}), [])
        for old, new in (('en: "x"', 'en: "z"'), ('  from: 2,', '  from: 3,'), ('  date: "2024-10"', '  date: "2024-11"')):
            self.assertIn(old, nine)
            self.assertTrue(problems({'snttc.html': nine.replace(old, new, 1)}, {'snttc.html': nine}), old)
        self.assertTrue(after(mark, ''))
        self.assertTrue(after(mark, f'<!-- {mark} -->'))
        self.assertTrue(after('  build: 2,', '  build: 4,'))
        self.assertTrue(after('  year: "2024"', '  year: "2025"'))
        build2 = page[page.index('  build: 2,'):page.index('  build: 1,')]
        self.assertTrue(after(build2, build2.replace('≥18% TBSA', '≥18 % TBSA')))
        self.assertTrue(after('Snoring respiration alone', 'Snoring alone'))
        self.assertTrue(after('A low threshold is used', 'A low threshold was used'))
        self.assertTrue(after('childNote: "Children are defined as individuals under 15', 'childNote: "Children are defined as individuals under 16'))
        self.assertTrue(problems({}, before))
        self.assertTrue(problems({'other.html': page}, before))
        self.assertTrue(problems({'snttc.html': page.replace('?build=2">', '?build=7">')}, {}))   # (marked, but never there)

    def test_the_pages_builds_are_read(self):
        text = (FOLDER / 'snttc.html').read_text(encoding='utf-8')
        self.assertEqual(builds(text).get('1'), '2017')
        self.assertEqual(len(builds(text)), len(re.findall(r'^  build: ', text, flags=re.M)))
        for build in builds(text):
            for what, part in said(text, build).items():
                self.assertTrue(part, what)


if __name__ == '__main__':
    unittest.main()
