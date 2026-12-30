#!/usr/bin/env python3
"""Offline checks for the public repository. Run from any directory."""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'android-app' / 'UnoOneAgent'
errors = []
links = 0


def check(condition, message):
    if not condition:
        errors.append(message)


class Embedded(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        self.refs.extend(v for k, v in attrs if k in ('src', 'href', 'poster') and v)


def inspect_document(path):
    global links
    content = path.read_text(encoding='utf-8-sig')
    html = Embedded()
    html.feed(content)
    for url in re.findall(r'\]\(([^\s)]+)\)', content) + html.refs:
        part = urlsplit(url)
        if part.scheme in ('https', 'http', 'mailto') or part.netloc:
            continue
        target = (path.parent / unquote(part.path)).resolve() if part.path else path
        valid = target.is_relative_to(ROOT) and target.exists()
        check(valid, f'{path.relative_to(ROOT)} missing local reference {url}')
        if valid and part.fragment and target.suffix == '.md':
            titles = re.findall(r'^#+\s+(.+)$', target.read_text(encoding='utf-8'), re.M)
            anchors = [re.sub(r'[^\w -]', '', t.lower()).strip().replace(' ', '-') for t in titles]
            check(unquote(part.fragment) in anchors, f'Unknown heading {url}')
        links += 1


def main():
    wrapper = APP / 'gradle/wrapper'
    check(sha256((wrapper / 'gradle-wrapper.jar').read_bytes()).hexdigest() ==
          '2db75c40782f5e8ba1fc278a5574bab070adccb2d21ca5a6e5ed840888448046',
          'Unexpected Gradle wrapper. Verify against gradle.org/release-checksums.')
    props = (wrapper / 'gradle-wrapper.properties').read_text().splitlines()
    check('distributionSha256Sum=f397b287023acdba1e9f6fc5ea72d22dd63669d59ed4a289a29b1a76eee151c6'
          in props, 'Expected pinned Gradle 8.11.1 binary distribution')
    for name in ['README.md', 'LICENSE', 'NOTICE.md', 'CONTRIBUTING.md', 'SECURITY.md',
                 'ROADMAP.md', 'SUPPORT.md', 'CODE_OF_CONDUCT.md',
                 '.github/ISSUE_TEMPLATE/bug.yml', '.github/ISSUE_TEMPLATE/feature.yml',
                 'packages/android-vault-jni/src/lib.rs', 'Cargo.lock']:
        check((ROOT / name).is_file(), f'Missing {name}')
    for name in ('unoone-mobile.svg', 'social.svg', 'header.svg', 'license.svg'):
        ElementTree.parse(ROOT / 'brand' / name)
    for icon in ('ic_launcher_foreground.xml', 'ic_launcher_background.xml'):
        ElementTree.parse(APP / 'app/src/main/res/drawable' / icon)
    license_name = (ROOT / 'LICENSE').read_text(encoding='utf-8').splitlines()[0]
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    check(f'[{license_name}](LICENSE)' in readme, 'README must link the named license')
    check(f'[![{license_name}](brand/license.svg)](LICENSE)' in readme,
          'README license badge must point to the license')
    for path in [*ROOT.glob('*.md'), *ROOT.glob('brand/*.md'), *APP.glob('*.md'), *APP.glob('docs/*.md'),
                 APP / 'docs/watch.html', ROOT / '.github/pull_request_template.md']:
        inspect_document(path)
    if (ROOT / '.git').exists():
        from subprocess import check_output
        tracked = check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
        for name in filter(None, tracked):
            check(not re.search(r'(?i)(?:^|/)(?:build|\.codex|\.gradle|\.idea|vault-core)/'
                                r'|(?:^|/)(?:local|signing)\.properties$|(?:^|/)\.env(?:\.|$)'
                                r'|espeak-ng-data\.zip$|\.(?:apk|aab|apks|so|pem|p12|jks|keystore|'
                                r'key|q8|gguf|safetensors|db|log|sqlite|hprof)$', name),
                  f'Private or generated file in index {name}')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Passed public tree checks and {links} local document references')
    return 0


if __name__ == '__main__':
    sys.exit(main())
