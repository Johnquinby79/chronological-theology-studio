# JS literal walker: yields (path, value, start, end) for each string literal; path = list of keys/indexes
import re
def walk(t):
    out=[]; stack=[]; i=0; n=len(t); pending=None
    # stack entries: [type, key_or_index]
    while i<n:
        c=t[i]
        if c in '"\x27\x60':
            q=c; j=i+1; buf=[]
            while t[j]!=q:
                if t[j]=='\\': j+=2; continue
                j+=1
            raw=t[i+1:j]
            # is this a key? look ahead for ':' 
            k=j+1
            while k<n and t[k] in ' \t\n': k+=1
            if stack and stack[-1][0]=='{' and k<n and t[k]==':' :
                stack[-1][1]=raw
            else:
                path=[e[1] for e in stack]
                out.append((path,raw,i,j+1,q))
            i=j+1; continue
        if c=='{': stack.append(['{',None])
        elif c=='[': stack.append(['[',0])
        elif c in '}]': stack.pop()
        elif c==',' and stack and stack[-1][0]=='[': stack[-1][1]+=1
        elif stack and stack[-1][0]=='{' and re.match(r'[A-Za-z_$]',c):
            m=re.match(r'[A-Za-z_$][\w$]*',t[i:])
            w=m.group(0); k=i+len(w)
            while k<n and t[k] in ' \t\n': k+=1
            if k<n and t[k]==':': stack[-1][1]=w
            i+=len(w); continue
        elif c=='/' and t[i+1:i+2]=='/':
            i=t.index('\n',i); continue
        i+=1
    return out
