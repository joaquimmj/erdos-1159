"""Query the arXiv API for the literature check; prints id | year | title | first 300 chars of abstract.
Usage: python3 arxiv_query.py "<search_query>" [max_results]   (search_query in arXiv API syntax)"""
import sys, urllib.request, urllib.parse, xml.etree.ElementTree as ET, time
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 25
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": q, "start": 0, "max_results": n, "sortBy": "relevance"})
data = urllib.request.urlopen(url, timeout=60).read()
ns = {"a": "http://www.w3.org/2005/Atom"}
for e in ET.fromstring(data).findall("a:entry", ns):
    i = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
    t = " ".join(e.find("a:title", ns).text.split())
    y = e.find("a:published", ns).text[:4]
    s = " ".join(e.find("a:summary", ns).text.split())[:300]
    print(f"{i} | {y} | {t} | {s}")
time.sleep(20)
