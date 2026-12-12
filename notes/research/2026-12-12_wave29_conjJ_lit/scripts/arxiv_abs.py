"""Print full metadata (authors, title, abstract) for given arXiv ids. Usage: python3 arxiv_abs.py id1 id2 ..."""
import sys, urllib.request, urllib.parse, xml.etree.ElementTree as ET
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": ",".join(sys.argv[1:]), "max_results": 50})
ns = {"a": "http://www.w3.org/2005/Atom"}
for e in ET.fromstring(urllib.request.urlopen(url, timeout=60).read()).findall("a:entry", ns):
    au = ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns))
    print("==", e.find("a:id", ns).text.rsplit("/abs/", 1)[-1], "|", au)
    print(" ".join(e.find("a:title", ns).text.split()))
    print(" ".join(e.find("a:summary", ns).text.split())); print()
