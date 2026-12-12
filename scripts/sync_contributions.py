"""Render the recent anonymous GitHub contribution calendar as responsive SVGs."""
import argparse
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

from generate_readme import ROOT, write_changed

WEEKS = 15


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.levels = {}

    def handle_starttag(self, tag, attributes):
        if tag != 'td':
            return
        attrs = dict(attributes)
        if ('ContributionCalendar-day' not in (attrs.get('class') or '').split()
                or not attrs.get('data-date') or attrs.get('data-level') is None):
            return
        day = date.fromisoformat(attrs['data-date'])
        level = int(attrs['data-level'])
        if not 0 <= level <= 4 or (day in self.levels and self.levels[day] != level):
            raise ValueError(f'Invalid GitHub contribution cell for {day}')
        self.levels[day] = level


def parse_window(html):
    calendar = ContributionCalendar()
    calendar.feed(html)
    if not calendar.levels:
        raise ValueError('GitHub returned no public contribution calendar')
    end = max(calendar.levels)
    start = end - timedelta(days=((end.weekday() + 1) % 7) + 7 * (WEEKS - 1))
    days = [start + timedelta(days=offset) for offset in range((end - start).days + 1)]
    if any(day not in calendar.levels for day in days):
        raise ValueError('GitHub returned an incomplete contribution window')
    return start, end, [(day, calendar.levels[day]) for day in days]


def fetch_public_calendar(username):
    if not re.fullmatch(r'[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*', username):
        raise ValueError('Invalid GitHub handle')
    request = Request(
        f'https://github.com/users/{username}/contributions',
        headers={'User-Agent': 'Gerke-profile-calendar/1.0', 'Accept-Language': 'en-US'},
    )
    with urlopen(request, timeout=30) as response:
        return response.read().decode('utf-8')


def box(x, y, size, level):
    return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="3" class="d{level}"/>'


def trail(x, y, step, row_step, size):
    points = [(x + col*step + size/2, y + row*row_step + size/2)
              for row in range(7) for col in (range(15) if row%2==0 else reversed(range(15)))]
    path = 'M' + ' L'.join(f'{a} {b}' for a,b in points)
    return (f'<path class="trail" d="{path}" fill="none" stroke="#9773ff" '
            'stroke-width="9" stroke-linecap="round" pathLength="110" stroke-dasharray="5 115"/>'
            f'<path class="trail" d="{path}" fill="none" stroke="#e9e3ff" '
            'stroke-width="5" stroke-linecap="round" pathLength="110" stroke-dasharray=".1 119.9"/>')

def chart(start, end, days, roles, compact):
    width, height = (420, 232) if compact else (840, 193)
    primary_role, *other_roles = roles
    if compact:
        x, y, step, row_step, size = 31, 83, 24, 20, 16
        text_x, title_y, roles_y = 28, 32, 56
    else:
        x, y, step, row_step, size = 426, 36, 25, 21, 17
        text_x, title_y, roles_y = 33, 85, 122

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="activity-title activity-desc">',
        f'<title id="activity-title">{escape(" / ".join(roles))}</title>',
        f'<desc id="activity-desc">{start} 至 {end} 的 GitHub 公开贡献日历，共显示十五周。</desc>',
        '<style>',
        '.panel{fill:#f3f2f7;stroke:#c7c9d6}.ink{fill:#202641}.muted{fill:#51596e}',
        '.d0{fill:#dedfe8}.d1{fill:#aceebb}.d2{fill:#4ac26b}.d3{fill:#2da44e}.d4{fill:#116329}',
        '@media (prefers-color-scheme:dark){',
        '.panel{fill:#1b2031;stroke:#464c64}.ink{fill:#eef0fb}.muted{fill:#b5bdd4}',
        '.d0{fill:#343849}.d1{fill:#0e6338}.d2{fill:#17894b}.d3{fill:#2bbd65}.d4{fill:#65e38e}',
        '}',
        '@keyframes reveal{from{opacity:0}to{opacity:1}}',
        '@media (prefers-reduced-motion:no-preference){',
        '.intro{animation:reveal .65s ease-out backwards}',
        '}',
        '.trail{opacity:0}@keyframes traverse{from{stroke-dashoffset:6}to{stroke-dashoffset:-114}}@media(prefers-reduced-motion:no-preference){.trail{opacity:1;animation:traverse 20s linear infinite}}',
        '</style>',
        f'<rect class="panel" x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="12"/>',
        '<g font-family="system-ui, Microsoft YaHei, sans-serif">',
        f'<text class="ink intro" x="{text_x}" y="{title_y}" font-size="{23 if compact else 34}" '
        f'font-weight="700">{escape(primary_role)}</text>',
        f'<text class="muted" x="{text_x}" y="{roles_y}" font-size="{15 if compact else 21}">'
        + ''.join(f'<tspan class="intro" style="animation-delay:{i * 850}ms">'
                  f'{" / " if i > 1 else ""}{escape(role)}</tspan>'
                  for i, role in enumerate(other_roles, 1)) + '</text>',
    ]
    previous_month = None
    for index in range(WEEKS):
        day = start + timedelta(weeks=index)
        if day.month != previous_month:
            out.append(f'<text class="muted" x="{x + index * step}" y="{y - 10}" '
                       f'font-size="{11 if compact else 13}">{day.month}月</text>')
            previous_month = day.month
    for day, level in days:
        column, row = divmod((day - start).days, 7)
        out.append(box(x + column * step, y + row * row_step, size, level))

    out.append(trail(x, y, step, row_step, size))
    out.extend(['</g>', '</svg>'])
    return '\n'.join(out) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--html', type=Path, help='render from a saved public GitHub response')
    args = parser.parse_args()
    profile = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))
    html = args.html.read_text(encoding='utf-8') if args.html else fetch_public_calendar(profile['github'])
    start, end, days = parse_window(html)
    folder = ROOT / 'assets' / 'contributions'
    folder.mkdir(parents=True, exist_ok=True)
    for name, compact in [('calendar.svg', False), ('calendar-compact.svg', True)]:
        write_changed(folder / name, chart(start, end, days, profile['roles'], compact))
    print(f'Rendered {len(days)} public days, from {start} through {end}.')


if __name__ == '__main__':
    main()
