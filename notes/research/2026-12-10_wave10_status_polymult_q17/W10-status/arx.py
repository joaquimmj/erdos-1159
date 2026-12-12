import sys,urllib.request,urllib.parse,re,xml.etree.ElementTree as ET
ns={'a':'http://www.w3.org/2005/Atom'}
for q in sys.argv[1:]:
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'sortBy':'submittedDate','sortOrder':'descending','max_results':'15'})
    d=urllib.request.urlopen(url,timeout=60).read()
    r=ET.fromstring(d)
    print('=== ',q)
    for e in r.findall('a:entry',ns):
        t=re.sub(r'\s+',' ',e.find('a:title',ns).text); pid=e.find('a:id',ns).text.split('/abs/')[-1]
        au=', '.join(x.find('a:name',ns).text for x in e.findall('a:author',ns))[:80]
        print(e.find('a:published',ns).text[:10],pid,'|',t,'|',au)
