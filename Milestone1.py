import json
import math
def solve(data):
    care=data['care_areas']
    a=data['side']
    s=(math.sqrt(3)/2)*a
    dx=(3*a)/2
    cen=math.sqrt(3)*a
    output=[]
    for i in range(len(care)):
        c=care[i]
        x,y,w,h=c[0],c[1],c[2],c[3]
        Y=math.ceil(w/dx)
        X=math.ceil(h/cen)

        for i in range(Y):
            for j in range(X):
                cx=x+a+(math.sqrt(3)/math.sqrt(math.sqrt(3)))*i*dx
                cy=y+cen/2+j*cen
                dy=y-cen/2+j*cen
                while dy<y+h:
                    dy=y-cen/2+j*cen
                    cx=round(cx,6)
                    cy=round(cy,6)
                    dy=round(dy,6)
                output.append([cx,dy])
            if x<=cx and x+a>=cx and y<=cy and y-h>=cy:
                continue    
            output.append([cx,cy])
            output.append([cx,dy])

    return output


with open('Milestone1_input.json','r') as file:
    data=json.load(file)
output=[]
for i in range(len(data)):
    output.append(solve(data[i]))
with open('output.json','w') as file:
    json.dump(output,file)
    






