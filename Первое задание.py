import random
import matplotlib.pyplot as plt
import math 

data = []
pi = math.pi

columns = [
    "N", 
    "MX", 
    "m", 
    "MX - m", 
    "DX",
    "g",
    "DX - g"
]

MX = (3 * 3**(1/2) - 3)/pi
DX = 1/2 - MX**2

def Sum(N):
    sum = 0
    for i in range(N):
        u = random.random()
        x_k = math.sin(pi/6 * (u+1))
        sum += x_k
    
    return sum

def Sum_kv(N):
    sum = 0
    for i in range(N):
        u = random.random()
        x_k = math.sin(pi/6 * (u+1))
        sum += x_k**2
    
    return sum

for i in range(0, 4):
    N = 80 * 10**i
    m = 1/N * Sum(N)
    g = 1/N * Sum_kv(N) - m**2
    data.append([
        f"{N}",
        f"{MX:.8f}", 
        f"{m:.8f}",
        f"{abs(MX - m):.8f}",
        f"{DX:.8f}",
        f"{g:.8f}",
        f"{abs(DX - g):.8f}"
    ])

fig, ax = plt.subplots(figsize=(14, 6))
ax.axis('off')  

table = ax.table(
    cellText=data,
    colLabels=columns,
    loc='center',
    cellLoc='center'
)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.2)

plt.tight_layout()
plt.show()