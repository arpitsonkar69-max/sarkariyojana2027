import json, os, re, hashlib
from datetime import datetime, timezone
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
import firebase_admin
from firebase_admin import credentials, firestore

KEYWORDS = {
 'jobs': ['recruitment','vacancy','भर्ती','आवेदन','online application','notification'],
 'result': ['result','परिणाम','रिजल्ट'],
 'admit': ['admit card',' प्रवेश पत्र','प्रवेश-पत्र','hall ticket'],
 'answerKeys': ['answer key','उत्तर कुंजी'],
 'syllabus': ['syllabus','पाठ्यक्रम'],
 'admission': ['admission','प्रवेश','counselling','काउंसलिंग']
}
HEADERS={'User-Agent':'Mozilla/5.0 (compatible; SarkariYojanaNoticeScanner/1.0; +https://sarkariyojana2027.web.app)'}

def category_for(text):
    t=text.lower()
    hits=[]
    for cat, words in KEYWORDS.items():
        score=sum(1 for w in words if w in t)
        if score: hits.append((score,cat))
    hits.sort(reverse=True)
    return hits[0][1] if hits else None

def main():
    cred_json=os.environ.get('FIREBASE_SERVICE_ACCOUNT')
    if not cred_json: raise RuntimeError('Missing FIREBASE_SERVICE_ACCOUNT secret')
    if not firebase_admin._apps:
        cred=credentials.Certificate(json.loads(cred_json));firebase_admin.initialize_app(cred)
    db=firestore.client()
    sources=json.load(open('agent/sources.json',encoding='utf-8'))
    added=0
    for source in sources:
        try:
            response=requests.get(source['url'],headers=HEADERS,timeout=25);response.raise_for_status()
            soup=BeautifulSoup(response.text,'html.parser')
            for a in soup.select('a[href]'):
                title=' '.join(a.get_text(' ',strip=True).split())
                href=urljoin(response.url,a.get('href',''))
                if len(title)<12 or len(title)>220: continue
                parsed=urlparse(href)
                if parsed.scheme not in ('http','https'): continue
                if parsed.netloc!=urlparse(source['url']).netloc: continue
                cat=category_for(title)
                if not cat: continue
                # Ignore generic navigation and links with no notice-like language.
                if len(title.split())<2: continue
                key=hashlib.sha256((href+'|'+title.lower()).encode()).hexdigest()
                ref=db.collection('ai_pending').document(key)
                if ref.get().exists: continue
                ref.set({'title':title,'url':href,'category':cat,'sourceName':source['name'],
                         'sourcePage':source['url'],'status':'pending',
                         'foundAt':firestore.SERVER_TIMESTAMP,
                         'scanner':'keyword-v1'})
                added+=1
        except Exception as exc:
            print(f"Source scan failed: {source['name']}: {exc}")
    print(f"Scan finished. New review candidates: {added}")

if __name__=='__main__': main()
