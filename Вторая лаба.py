import random
import matplotlib.pyplot as plt

data = []

columns = [
    "N", 
    "MX", 
    "m", 
    "MX - m", 
    "DX",
    "g",
    "DX - g"
]

MX = 30.2
DX = 276.56

x = [-3, -2, 34, 41]

n = 4

def sum_k(N):
    for i in range(N):
        u = random.random()
        if 0 < u <= 0.1:
            k[0] +=1
        elif 0.1 < u <= 0.2:
            k[1] +=1
        elif 0.2 < u <= 0.5:
            k[2] +=1
        else:
            k[3] +=1

    

def Sum(N):
    sum = 0
    sum_k(N)
    for i in range(n):
        sum += k[i] * x[i]

    k[i] *= N
    
    return sum

def Sum_kv(N):
    sum = 0
    sum_k(N)
    for i in range(n):
        sum += k[i] * x[i]**2

    k[i] *= N
    
    return sum

for i in range(0, 5):
    N = 100 * 10**i
    k = [0] * 4
    m = 1/N * Sum(N)
    k = [0] * 4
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