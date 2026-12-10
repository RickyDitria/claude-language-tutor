import json,sys
d=json.load(open(sys.argv[1],encoding='utf8'))
with open(sys.argv[2],'w',encoding='utf8') as f:
    f.write("# Cantonese core words: quick-browse view of cantonese-core-words.json (the JSON is the source of truth).\n")
    f.write("# Columns: rank, traditional, simplified, jyutping, tones, pos, meaning, register, written equivalent, list, needs_review\n")
    f.write("rank\ttraditional\tsimplified\tjyutping\ttones\tpos\tmeaning_english\tregister\twritten_equivalent\tlist\tneeds_review\n")
    for c in d['cards']:
        we=' / '.join((w['traditional']+(' '+w['jyutping'] if w['jyutping'] else '')) for w in (c['written_equivalent'] or []))
        f.write('\t'.join([str(c['frequency']['rank'] or '-'),c['traditional'],c['simplified'],c['jyutping'],c['tone_pattern'],c['pos'],c['meaning_english'],c['register'],we,c['list'],','.join(c['needs_review'])])+'\n')
