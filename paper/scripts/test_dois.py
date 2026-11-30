import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

dois = [
    ('Alok 2023', '10.1145/3588001.3609361'),
    ('Nasrin 2020', '10.1007/978-981-32-9042-6_24'),
    ('Frenken & Schor 2017', '10.1016/j.eist.2017.01.003'),
    ('Martin 2010', '10.3141/2143-19'),
    ('Hansson 2021', '10.1145/3411764.3445069'),
    ('Nilsson 2016', '10.1038/534320a'),
    ('Bremer 2022', '10.1145/3491102.3517609'),
    ('Zimmerman 2007', '10.1145/1240624.1240704'),
    ('Nuseibeh 2000', '10.1145/336512.336523'),
    ('Sharp 1999', '10.1109/DEXA.1999.795198'),
    ('Ert 2016', '10.1016/j.tourman.2016.01.013'),
    ('Lee 2015', '10.1145/2702123.2702548'),
    ('Furuhata 2013', '10.1016/trb.2013.08.012'),
    ('Chaudhry 2018', '10.1016/j.procs.2018.04.146'),
    ('Dillahunt 2015', '10.1145/2702123.2702189'),
]

# Note: Furuhata is 10.1016/j.trb.2013.08.012
dois[12] = ('Furuhata 2013', '10.1016/j.trb.2013.08.012')

print("Validating DOIs via CrossRef...")
for name, doi in dois:
    url = f'https://api.crossref.org/works/{doi}'
    req = urllib.request.Request(url, headers={'User-Agent': 'mailto:researcher@ourride.org'})
    try:
        resp = urllib.request.urlopen(req, context=ctx, timeout=15)
        data = json.loads(resp.read().decode('utf-8'))
        title = data['message']['title'][0] if 'title' in data['message'] and data['message']['title'] else 'No title'
        print(f'{name} ({doi}): CrossRef 200 OK -> "{title[:60]}"')
    except Exception as e:
        print(f'{name} ({doi}): ERROR {e}')
