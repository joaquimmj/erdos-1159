"""arxiv.org abstract search (phrase-aware): python3 arxs.py OUTDIR 'query' ...  prints id | title"""
import sys, time, urllib.parse, urllib.request, re, os, html
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for q in sys.argv[2:]:
    url = 'https://arxiv.org/search/?' + urllib.parse.urlencode(
        {'query': q, 'searchtype': 'all', 'size': 100, 'order': ''})
    try:
        data = urllib.request.urlopen(url, timeout=60).read().decode('utf8', 'replace')
    except Exception as e:
        print('ERR', q, e); continue
    open(os.path.join(out, re.sub(r'[^A-Za-z0-9]+', '_', q)[:80] + '.html'), 'w').write(data)
    print('### ', q)
    for m in re.finditer(r'arxiv.org/abs/([^"]+)".*?<p class="title is-5 mathjax">(.*?)</p>', data, re.S):
        print(m.group(1), '|', ' '.join(html.unescape(re.sub('<[^>]+>', '', m.group(2))).split()))
    time.sleep(3)
