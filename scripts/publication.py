"""Render public data from its recorded dates. Never use the build or viewing date."""
from datetime import date
from html import escape
import json
import re


def time_label(value):
    day = date.fromisoformat(value)
    return f'<time datetime="{day.isoformat()}">{day.year}年{day.month}月{day.day}日</time>'


def home(text, record):
    if not re.fullmatch(r'[1-9][0-9]*[+]?', record['count']):
        raise ValueError('Invalid reported case count')
    details = [escape(record['source'])]
    cutoff = record.get('asOf')
    if cutoff:
        if date.fromisoformat(cutoff) > date.fromisoformat(record['updated']):
            raise ValueError('Case count cutoff is later than data record')
        if not record.get('basis'):
            raise ValueError('A confirmed cutoff requires a counting basis')
        details += [escape(record['basis']), '统计截至' + time_label(cutoff)]
    else:
        details.append('资料更新于' + time_label(record['updated']))
    figure = '<div><dt>累计承办案件</dt><dd><strong>' + record['count'] + '</strong> 件</dd></div>'
    note = '<div class="caseload-source">' + ''.join(f'<span>{d}</span>' for d in details) + '</div>'
    for key, value in [('CASELOAD_VALUE',figure), ('CASELOAD_SOURCE',note)]:
        marker = f'<!-- {key} -->'
        if text.count(marker) != 1:
            raise ValueError('Missing or repeated ' + marker)
        text = text.replace(marker, value)
    return text


def article(text):
    graph = json.loads(text.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0])
    story, = [item for item in graph['@graph'] if item['@type'] == 'Article']
    published, modified = story['datePublished'], story['dateModified']
    if date.fromisoformat(modified) < date.fromisoformat(published):
        raise ValueError('Article modification cannot predate publication')
    meta = (f'<meta property="article:published_time" content="{published}">'
            f'<meta property="article:modified_time" content="{modified}">')
    dates = [f'<span>本站发布于{time_label(published)}</span>']
    if modified != published:
        dates.append(f'<span>更新于{time_label(modified)}</span>')
    block = '<div class="publication-dates">' + ''.join(dates) + '</div>'
    if text.count('<div class="by">') != 1 or text.count('</head>') != 1:
        raise ValueError('Article missing its unique byline or head')
    before, after = text.split('<div class="by">')
    byline, rest = after.split('</div>', 1)
    text = before + '<div class="by">' + byline + '</div>' + block + rest
    return text.replace('</head>', meta + '</head>'), modified
