"""Build the two Markdown pages from the publication data, or compare them with --check."""
import argparse
import json
import os
import re
import sys
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
NOTICE = '<!-- Generated from profile.json and projects.json. See docs/MAINTENANCE.md. -->'
SECTIONS = (
    ('works', '精选项目', '更多精选项目'),
    ('knowledge', '知识文档', '更多知识文档'),
    ('skills', 'Skills', '更多 Skills'),
)

def plain(value):
    """Escape editorial text so punctuation cannot create Markdown links or HTML."""
    if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
        raise ValueError(f'Expected one nonempty line of text: {value!r}')
    return re.sub(r'([\\\[\]*_`|])', r'\\\1', escape(value, quote=False))

def url(value):
    if re.fullmatch(r'docs/[A-Za-z0-9_-]+\.md', value):
        if not (ROOT / value).is_file():
            raise ValueError(f'Missing project page: {value}')
        return value
    parts = urlsplit(value)
    if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password:
        raise ValueError(f'Expected public HTTPS URL: {value!r}')
    if any(c.isspace() or c in '<>()\\' for c in value):
        raise ValueError(f'Please URL-encode reserved characters: {value!r}')
    return value

def link(label, target):
    return f'[{plain(label)}]({url(target)})'

def cover_path(value):
    if not re.fullmatch(r'assets/projects/[A-Za-z0-9_-]+\.(?:webp|png|jpg)', value):
        raise ValueError(f'Invalid cover path: {value!r}')
    if not (ROOT / value).is_file():
        raise ValueError(f'Missing cover: {value}')
    return value

def read_data():
    def load(name):
        return json.loads((ROOT / name).read_text(encoding='utf-8'))
    profile, projects = load('profile.json'), load('projects.json')
    plain(profile['brand'])
    for role in profile['roles']:
        plain(role)
    if not re.fullmatch(r'[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*', profile['github']):
        raise ValueError('Invalid GitHub handle')
    for project in projects:
        if type(project['featured']) is not bool:
            raise ValueError('featured must be true or false')
        if not isinstance(project['tags'], list) or not project['tags']:
            raise ValueError('Each project needs a list of technology tags')
        if project.get('section', 'works') not in {key for key, _, _ in SECTIONS}:
            raise ValueError(f'Unknown section for {project["name"]}')
        cover_path(project['cover'])
    if len({p['url'] for p in projects}) != len(projects):
        raise ValueError('Project URLs must be unique')
    return profile, projects

def description(project):
    title = link(project['name'], project['url'])
    tags = ' · '.join(plain(tag) for tag in project['tags'])
    return f'**{title}**　{tags}\n\n{plain(project["summary"])}'

def image_link(project, width):
    target = escape(url(project['url']), quote=True)
    cover = cover_path(project['cover'])
    alt = escape(f'{project["name"]}。{project["alt"]}。{project["summary"]}', quote=True)
    return f'<a href="{target}"><picture><img src="{cover}" width="{width}" alt="{alt}"></picture></a>'

def gallery(projects):
    rows = []
    for start in range(0, len(projects), 2):
        pair = projects[start:start+2]
        pictures = '\n  '.join(image_link(project, '49%') for project in pair)
        rows.append(f'<p>\n  {pictures}\n</p>')
    return rows

def catalog_entry(project):
    return '\n\n'.join([
        f'### {plain(project["name"])}',
        image_link(project, '600'),
        description(project),
        plain(project['detail']),
    ])

def documents(profile, projects):
    alt = escape(f'{profile["brand"]} 靠在床头用笔记本电脑写代码', quote=True)
    jacket = ('<p align="center"><a href="PROJECTS.md"><picture>\n'
              '  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero/compact-night.webp">\n'
              '  <source media="(max-width: 600px)" srcset="assets/hero/compact.webp">\n'
              '  <source media="(prefers-color-scheme: dark)" srcset="assets/hero/night.webp">\n'
              f'  <img src="assets/hero/cover.webp" width="1400" alt="{alt}">\n'
              '</picture></a></p>')
    navigation = ' · '.join([
        '<a href="PROJECTS.md">项目目录</a>',
        *[f'<a href="{escape(url(item["url"]), quote=True)}">{escape(item["label"])}</a>'
          for item in profile['links']],
    ])
    activity_alt = escape(' / '.join(profile['roles']) + ' · GitHub 公开贡献日历', quote=True)
    activity = ('<p align="center"><picture>\n'
                '  <source media="(max-width: 600px)" srcset="assets/contributions/calendar-compact.svg">\n'
                '  <img src="assets/contributions/calendar.svg" width="1400" '
                f'alt="{activity_alt}">\n'
                '</picture></p>')
    home = [NOTICE, jacket, activity, f'<p align="center">{navigation}</p>']
    catalog = [NOTICE, '# 项目目录 · Works Index', '[返回个人主页](README.md)']
    for key, heading, more in SECTIONS:
        group = [project for project in projects if project.get('section', 'works') == key]
        featured = [project for project in group if project['featured']]
        if group:
            catalog.extend([f'## {heading}', *map(catalog_entry, group)])
        if featured:
            home.extend(['---', f'## {heading}', *gallery(featured[:2])])
        if len(featured) > 2:
            home.extend([f'<details>\n<summary><strong>{more}</strong></summary>',
                         *gallery(featured[2:]), '</details>'])
    return {name: '\n\n'.join(part for part in parts if part)+'\n'
            for name, parts in [('README.md', home), ('PROJECTS.md', catalog)]}

def write_changed(path, content):
    if path.is_file() and path.read_text(encoding='utf-8') == content:
        return
    with NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n', delete=False,
                            dir=path.parent, suffix='.tmp') as out:
        out.write(content)
    os.replace(out.name, path)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    docs = documents(*read_data())
    for name, content in docs.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_text(encoding='utf-8') != content:
                sys.exit(f'{name} is missing or stale. Run scripts/generate_readme.py')
        else:
            write_changed(path, content)
    print('Markdown is current.' if args.check else 'Built README.md and PROJECTS.md.')

if __name__ == '__main__':
    main()

