import re
G22=['Lando Norris','Oscar Piastri','George Russell','Kimi Antonelli','Max Verstappen','Isack Hadjar','Charles Leclerc','Lewis Hamilton','Alex Albon','Carlos Sainz','Liam Lawson','Arvid Lindblad','Fernando Alonso','Lance Stroll','Oliver Bearman','Esteban Ocon','Nico Hulkenberg','Gabriel Bortoleto','Pierre Gasly','Franco Colapinto','Sergio Perez','Valtteri Bottas']
def initials(n):
    w=n.split(); return (w[0][0]+w[-1][0]).upper()
def parse(path,nocode_prefix=None):
    secs=[];cur=None;auto_n={}
    for raw in open(path,encoding='utf-8'):
        l=raw.strip()
        if not l: continue
        if l.startswith('## '):
            parts=[p.strip() for p in l[3:].split('|')]
            name,kind=parts[0],parts[1]; pars=parts[2] if len(parts)>2 else ''
            pl=[]
            for p in pars.split(';'):
                p=p.strip()
                if not p: continue
                m=re.search(r'\s*(1/1|/\s*\d+)$',p); d={'n':p[:m.start()].strip() if m else p}
                if m: d['run']=m.group(1).replace(' ','')
                if not d['n']: d['n']='Numbered'
                pl.append(d)
            cur={'name':name,'kind':kind,'parallels':pl,'cards':[]};secs.append(cur);continue
        if l.startswith('@G22 '):
            bits=l[5:].split(' +');pre=bits[0].strip()
            # standard 2-letter initials codes as published (AA, AL, CL ...)
            for n in G22: cur['cards'].append([pre+initials(n),n,'','',''])
            for b in bits[1:]:
                c,n=b.split(':',1); cur['cards'].append([pre+c,n.replace('_',' '),'','',''])
            cur['cards'].sort(key=lambda c:c[0]);continue
        if l.startswith('@SEQ '):
            rest=l[5:].split(' ',1);pre=rest[0];extra=rest[1].split('|') if len(rest)>1 else []
            for i,n in enumerate(G22+extra): cur['cards'].append([f'{pre}{i+1}',n,'','',''])
            continue
        if l.startswith('- '):  # no code
            nm=l[2:].strip();sub=''
            m=re.match(r'(.*)\s\[(.+)\]$',nm)
            if m: nm,sub=m.group(1),m.group(2)
            cur['cards'].append(['',nm,sub,'',''])
            continue
        c,n=l.split(' ',1); cur['cards'].append([c,n.strip(),'','',''])
    return secs
