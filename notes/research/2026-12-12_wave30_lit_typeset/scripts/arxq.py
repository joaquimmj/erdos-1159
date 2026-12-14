"""arXiv API query helper: python3 arxq.py OUTDIR 'query1' 'query2' ...
Writes OUTDIR/<n>.xml and prints id | date | title (one line per entry). Sleeps 4 s between queries."""
import sys, time, urllib.parse, urllib.request, re, os, xml.etree.ElementTree as ET
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
NS = {'a': 'http://www.w3.org/2005/Atom'}
for i, q in enumerate(sys.argv[2:]):
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(
        {'search_query': q, 'max_results': 60, 'sortBy': 'relevance'})
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(url, timeout=60).read()
            break
        except Exception as e:
            print('ERR', e); time.sleep(10); data = b''
    fn = os.path.join(out, re.sub(r'[^A-Za-z0-9]+', '_', q)[:80] + '.xml')
    open(fn, 'wb').write(data)
    print('### ', q)
    try:
        root = ET.fromstring(data)
        for e in root.findall('a:entry', NS):
            aid = e.find('a:id', NS).text.split('/abs/')[-1]
            t = ' '.join(e.find('a:title', NS).text.split())
            d = e.find('a:published', NS).text[:10]
            print(f'{aid} | {d} | {t}')
    except Exception as ex:
        print('parse error', ex, data[:200])
    time.sleep(4)
