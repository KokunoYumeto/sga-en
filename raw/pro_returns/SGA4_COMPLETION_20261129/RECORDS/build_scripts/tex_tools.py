"""Small balanced-argument utilities for this edition's reproducible edits."""
import re, hashlib, unicodedata

def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def escaped(s, i):
    j=i-1
    while j>=0 and s[j]=='\\': j-=1
    return (i-j-1)%2==1

def group(s, p):
    while p<len(s) and s[p].isspace(): p+=1
    if p>=len(s) or s[p]!='{': raise ValueError(('expected brace',p,s[p:p+50]))
    start=p+1; n=1; p+=1
    while p<len(s):
        if s[p]=='%' and not escaped(s,p):
            q=s.find('\n',p); p=len(s) if q<0 else q; continue
        if not escaped(s,p):
            if s[p]=='{': n+=1
            elif s[p]=='}':
                n-=1
                if not n:return s[start:p],p+1
        p+=1
    raise ValueError(('unclosed group',start))

def calls(s, name, argc=1):
    for m in re.finditer(r'\\'+re.escape(name)+r'(?![A-Za-z@])',s):
        p=m.end(); args=[]
        try:
            for _ in range(argc): a,p=group(s,p);args.append(a)
        except ValueError:continue
        yield dict(start=m.start(),end=p,args=args,macro=name)

def apply_spans(s, changes):
    changes=sorted(changes,key=lambda x:(x['start'],x['end']))
    last=-1
    for c in changes:
        if c['start']<last:raise ValueError(('overlapping changes',c.get('id'),c['start'],last))
        if 'old' in c and s[c['start']:c['end']]!=c['old']:raise ValueError(('source mismatch',c.get('id')))
        if 'old_sha256' in c and sha(s[c['start']:c['end']])!=c['old_sha256']:raise ValueError(('source hash mismatch',c.get('id')))
        last=c['end']
    # Build once rather than copying a multi-million-character master per edit.
    # Stable ascending order preserves the original order of co-located inserts.
    parts=[];last=0
    for c in changes:
        parts.extend((s[last:c['start']],c['new']))
        last=c['end']
    parts.append(s[last:])
    return ''.join(parts)

def text_tex(s):
    mapping={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','_':r'\_','%':r'\%','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    out=[]
    for c in str(s):
        if c in mapping:out.append(mapping[c])
        elif c=='\u2009':out.append(r'\hspace{0.16667em}')
        elif c=='\u202f':out.append(r'\nobreak\hspace{0.16667em}')
        elif unicodedata.category(c)=='Sm' or 0x1d400<=ord(c)<=0x1d7ff or 0x0370<=ord(c)<=0x03ff or 0x2100<=ord(c)<=0x21ff or c in '′″‴':
            out.append(r'\ensuremath{'+c+'}')
        else:out.append(c)
    return ''.join(out)

def code_tex(s):
    s=' '.join(str(s).split())
    return ''.join(text_tex(c)+(r'\allowbreak{}' if c in '\\{}[](),;:/_=+-' else '') for c in s)

def without_notes(s):
    """Discard note arguments; never store their wording in the result."""
    spans=[]
    for name in ('nde','ndetext','acorriger'):
        for c in calls(s,name):spans.append({**c,'new':''})
    # Keep only outer removals if a correction wrapper contains a note.
    chosen=[]
    for c in sorted(spans,key=lambda x:(x['start'],-x['end'])):
        if not chosen or c['start']>=chosen[-1]['end']:chosen.append(c)
    s=apply_spans(s,chosen)
    # An excerpt may terminate in an incomplete original note: suppress its tail.
    m=re.search(r'\\(?:nde|ndetext|acorriger)(?![A-Za-z])',s)
    if m:s=s[:m.start()]+' [editorial note omitted; source identified by hash]'
    return s
