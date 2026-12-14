"""Compare a local sitemap or sitemap index with an optional crawl CSV. No network."""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

LIMIT = 52_428_800

def valid_url(value):
    try:
        parsed = urlsplit(value)
        _ = parsed.port
        return (parsed.scheme in ('http','https') and bool(parsed.hostname)
                and not parsed.username and '#' not in value
                and not any(ch.isspace() for ch in value))
    except ValueError:
        return False

def audit(xml, crawl=None):
    with Path(xml).open('rb') as f:
        data = f.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError('Split the sitemap. It exceeds 50 MiB uncompressed.')
    source = data.decode('utf-8-sig')
    if '<!DOCTYPE' in source or '<!ENTITY' in source or '\x00' in source:
        raise ValueError('Use plain UTF-8 XML without DTDs or entities.')
    root = ET.fromstring(source)
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    kind = root.tag.removeprefix(ns)
    if kind not in ('urlset','sitemapindex'):
        raise ValueError('Expected sitemap urlset or sitemapindex.')
    issues = []
    def flag(code, url='', row=None):
        issues.append(dict(issue=code, url=url, row=row))
    if not root.tag.startswith(ns):
        flag('missing_namespace')
        ns = ''
    entries = root.findall(ns + ('url' if kind=='urlset' else 'sitemap'))
    if not entries:
        flag('empty_sitemap')
    if len(entries)>50000:
        flag('split_over_50000')
    seen = set()
    for i, entry in enumerate(entries,1):
        loc = (entry.findtext(ns+'loc') or '').strip()
        if not valid_url(loc) or len(loc)>=2048:
            flag('invalid_location',loc,i)
            continue
        if loc in seen:
            flag('duplicate_location',loc,i)
        seen.add(loc)
        date = entry.findtext(ns+'lastmod')
        if date is not None:
            try:
                if not re.fullmatch(r'\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2}))?',date.strip()):
                    raise ValueError()
                datetime.fromisoformat(date.strip().replace('Z','+00:00'))
            except ValueError:
                flag('check_lastmod',loc,i)
    result = dict(kind=kind, entries=len(entries), unique_locations=len(seen), issues=issues)
    if kind=='sitemapindex':
        result['children']=sorted(seen)
        result['note']='Review child files separately. No pages compared.'
    elif crawl:
        matched=set()
        with Path(crawl).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if not {'url','status'} <= set(reader.fieldnames or []):
                raise ValueError('CSV requires url,status columns.')
            for i,row in enumerate(reader,2):
                url=(row['url'] or '').strip()
                if not valid_url(url):
                    flag('invalid_crawl_url',url,i)
                    continue
                status=(row['status'] or '').strip()
                canonical=(row.get('canonical') or '').strip()
                noindex='noindex' in re.split(r'[\s,]+',(row.get('robots') or '').lower())
                if url in seen:
                    if url in matched:
                        flag('duplicate_crawl_row',url,i)
                    matched.add(url)
                    if status!='200':
                        flag('review_status_'+(status or 'unknown'),url,i)
                    if noindex:
                        flag('sitemap_noindex',url,i)
                    if canonical and canonical!=url:
                        flag('canonical_differs',url,i)
                    if (row.get('inlinks') or '').strip()=='0':
                        flag('check_internal_discovery',url,i)
                elif status=='200' and not noindex and canonical in ('',url):
                    flag('review_for_inclusion',url,i)
        for url in sorted(seen-matched):
            flag('no_crawl_evidence',url)
        result['matched']=len(matched)
    result['counts']=dict(Counter(x['issue'] for x in issues))
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sitemap')
    parser.add_argument('crawl',nargs='?')
    args=parser.parse_args()
    try:
        print(json.dumps(audit(args.sitemap,args.crawl),indent=2))
    except (ValueError,OSError,ET.ParseError,csv.Error) as error:
        sys.exit(str(error))
