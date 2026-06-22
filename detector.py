import re

SUSPICIOUS=[
'verify','urgent','click here','login','password',
'bank','suspended','lottery','winner','claim',
'free','account','update','confirm'
]

def analyze_email(text):
    score=0
    findings=[]

    urls=re.findall(r'https?://\S+|www\.\S+',text)
    if urls:
        score+=3
        findings.append(f'Contains {len(urls)} URL(s)')

    for word in SUSPICIOUS:
        if word.lower() in text.lower():
            score+=1

    if 'urgent' in text.lower():
        findings.append('Urgency language detected')

    if 'password' in text.lower():
        findings.append('Password request detected')

    if score>=5:
        label='Phishing'
    else:
        label='Safe'

    return {'label':label,'score':score,'findings':findings}
