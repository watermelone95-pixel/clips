import json,sys
e=json.load(open('ev.json'));C=sorted(e['CUTS']+[0]);a,b=float(sys.argv[1]),float(sys.argv[2]);o=[]
for x,y in zip(C,C[1:]+[e['DUR']]):
    if a<=x<b:
        y=min(y,x+5);o+= [x+.35,y-.12] if y-x>1.5 else [x+(y-x)*.6]
print(','.join('%.2f'%t for t in o))
