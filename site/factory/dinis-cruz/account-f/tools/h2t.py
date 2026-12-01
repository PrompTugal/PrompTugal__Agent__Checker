import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg','nav','footer','header'): s.skip+=1
        if t in('p','br','li','h1','h2','h3','div'): s.o.append('\n')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg','nav','footer','header'): s.skip=max(0,s.skip-1)
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
p=P(); p.feed(open(sys.argv[1],errors='ignore').read())
t=html.unescape(''.join(p.o)); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
