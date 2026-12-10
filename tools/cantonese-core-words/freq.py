import sys, os, re, collections, json
d = sys.argv[1]
cnt = collections.Counter(); pos = collections.defaultdict(collections.Counter); files=collections.defaultdict(set)
total=0
for fn in sorted(os.listdir(d)):
    if not fn.endswith('.cha'): continue
    lines=[]
    for l in open(os.path.join(d,fn),encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('\t') and lines: lines[-1]+=' '+l.strip()
        else: lines.append(l)
    utt=None
    for l in lines:
        if l.startswith('*'): utt=l.split('\t',1)[1].split()
        elif l.startswith('%mor:') and utt:
            mor=l.split('\t',1)[1].split()
            if len(mor)!=len(utt): utt=None; continue
            for w,m in zip(utt,mor):
                if '|' not in m: continue
                p,j=m.split('|',1)
                if not re.search('[㐀-鿿\U00020000-\U0002ffff]',w): continue
                key=(w,j); cnt[key]+=1; pos[key][p]+=1; files[key].add(fn); total+=1
            utt=None
out=[{"word":w,"jyutping":j,"count":c,"files":len(files[(w,j)]),"pos":pos[(w,j)].most_common(1)[0][0]} for (w,j),c in cnt.most_common()]
json.dump({"total_tokens":total,"items":out},open(sys.argv[2],'w'),ensure_ascii=False)
print(total,len(out))
for i,o in enumerate(out[:400]): print(i+1,o['word'],o['jyutping'],o['count'],o['files'],o['pos'])
