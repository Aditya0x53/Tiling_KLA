import json
import math

def solve(data):
    care = data['care_areas']
    a = data['side']
    
    dx = 1.5 * a              
    cen = math.sqrt(3) * a     
    visit = set()
    output = []

    for c in care:
        x, y, w, h = c[0], c[1], c[2], c[3]
        
        cols = math.ceil(w / dx) + 1
        rows = math.ceil(h / cen) + 1

        for col in range(cols):
            for row in range(rows):
                cx = x + (a / 2) + col * dx
                yToput = (cen / 2) if (col % 2 == 1) else 0
                cy = y + (cen / 2) + row * cen - yToput

                if cx <= x + w + a and cy <= y + h + (cen / 2):
                    pt = (round(cx, 6), round(cy, 6))
                    if pt not in visit:
                        visit.add(pt)
                        output.append(list(pt))

    return output

with open('Milestone1_input.json', 'r') as file:
    data = json.load(file)

output = [solve(item) for item in data]

with open('output.json', 'w') as file:
    json.dump(output, file, indent=2)
