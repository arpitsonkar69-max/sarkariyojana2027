SARKARI YOJANA 2027 - FREE AUTOMATIC NOTICE SCANNER

इस ZIP में मौजूदा public index.html और Admin Panel को रखा गया है। Admin Panel में नया “AI Updates” tab जोड़ा गया है। यह अभी पूर्ण AI नहीं, बल्कि free keyword-based notice scanner है। यह चुनी हुई सरकारी वेबसाइटों के अपने पेज पर मौजूद लिंक जाँचकर संभावित सूचनाएँ Firestore के ai_pending collection में भेजता है। Admin को लिंक खोलकर जाँचने के बाद ही Approve & Publish करना है।

चलाने के लिए आवश्यक सेटअप (GitHub Actions free tier + Firebase Spark/free tier):
1. ZIP extract करके पूरा folder GitHub के एक नए/private repository में upload करें।
2. Firebase Console > Project settings > Service accounts > Generate new private key से service-account JSON लें। इसे सार्वजनिक न करें।
3. GitHub repository > Settings > Secrets and variables > Actions > New repository secret:
   Name: FIREBASE_SERVICE_ACCOUNT
   Value: पूरे JSON file की सामग्री
4. GitHub > Actions में “Sarkari Yojana notice scan” workflow खोलकर Run workflow दबाएँ। इसके बाद हर 6 घंटे में scan schedule होगा।
5. Website के Admin Panel में login करके AI Updates tab खोलें।

जरूरी:
- Firebase Authentication admin account और Firestore security rules पहले से सही होने चाहिए।
- Service account key केवल GitHub Secret में रखें; HTML/JS में कभी न डालें।
- पहली बार workflow चलाने के बाद Admin Panel में pending items दिखाई देने चाहिए।
- Scanner हर portal पर केवल सार्वजनिक homepage links पढ़ता है; CAPTCHA/login के पीछे की सामग्री नहीं पढ़ता। सभी candidate सही/नई सूचना हों, इसकी गारंटी नहीं। इसलिए auto-publish जानबूझकर बंद है।
- GitHub Actions और Firebase के free quotas/limits लागू होते हैं।
- वेबसाइट में पुराना Firebase config यथावत है।

नई आधिकारिक वेबसाइट जोड़ने के लिए agent/sources.json में {"name":"Portal name","url":"https://..."} जोड़ें।
