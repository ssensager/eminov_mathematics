import tkinter as tk
import random
from math import *
import matplotlib.pyplot as plt
import numpy as np

def build_histogram(data, m=None):
    n = len(data)
    
    if m is None:
        m = int(1 + 3.322 * np.log10(n))

    x_min = np.min(data)
    x_max = np.max(data)
    
    h = (x_max - x_min) / m
    
    intervals = []
    heights = []
    counts = []
    om = 0
    for i in range(m):
        left_bound = x_min + i * h
        right_bound = x_min + (i + 1) * h
        
        if i < m - 1:
            count = np.sum((data >= left_bound) & (data < right_bound))
        else:
            count = np.sum((data >= left_bound) & (data <= right_bound))
        
        height = count / (n * h)
        om += (count-n*1/m)**2/n*1/m

        intervals.append((left_bound, right_bound))
        heights.append(height)
        counts.append(count)
    
    return intervals, heights, counts, h, om

def plot_histogram(intervals, heights, counts, h, data, om):
    fig, (ax1) = plt.subplots(1, 1, figsize=(12, 4))
    
    for i, ((left, right), height) in enumerate(zip(intervals, heights)):
        rect = plt.Rectangle((left, 0), h, height, 
                           alpha=0.7, edgecolor='black', linewidth=1)
        ax1.add_patch(rect)
        
        ax1.text((left + right) / 2, height + 0.01, f'{counts[i]}', 
                ha='center', va='bottom', fontsize=9)
    
    ax1.set_xlim(intervals[0][0] - 0.1 * h, intervals[-1][1] + 0.1 * h)
    ax1.set_ylim(0, max(heights) * 1.1)
    ax1.grid(True, alpha=0.3)
    ax1.text(0.02, 0.98, om, transform=ax1.transAxes, fontsize=10,
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.show()


def calculate_differences():
    text_output.delete(1.0, tk.END)
    a = float(entry1.get())
    b = float(entry2.get())
    N = int(entry3.get())

    MX = (a+b)/2
    DX = (b-a)**2/12

    total_sum, total_sum_sq = generate_values(a, b, N)
    print(f"Теоретические значения: MX={MX:.6f}, DX={DX:.6f}")

    m = total_sum / N
    g = total_sum_sq / N - m**2
    

    d1 = abs(MX - m)
    d2 = abs(DX - g)
    
    entry_1.delete(0, tk.END)
    entry_1.insert(0, f"{d1:.6f}")
    
    entry_2.delete(0, tk.END)
    entry_2.insert(0, f"{d2:.6f}")
        

def generate_values(a, b, N):
    total_sum = 0
    total_sum_sq = 0
    numbers_per_line = 8
    line_numbers = []
    a_u = []
    for i in range(N):
        u = random.random()
        a_u.append(u)
        x_k = u * (b - a) + a
        
        line_numbers.append(f"{x_k:.6f}")
        
        if (len(line_numbers) == numbers_per_line or i == 21-1) and i < 21:
            line_text = "   ".join(line_numbers)
            text_output.insert(tk.END, line_text + "\n")
            line_numbers = []
        
        total_sum += x_k
        total_sum_sq += x_k**2
    intervals, heights, counts, h, em = build_histogram(a_u)
    plot_histogram(intervals, heights, counts, h, a_u, em)
    
    return total_sum, total_sum_sq

root = tk.Tk()
root.geometry("500x400")
root.title("Генератор случайных чисел")

main_frame = tk.Frame(root)
main_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=15)

frame_input = tk.Frame(main_frame)
frame_input.pack(pady=10)

tk.Label(frame_input, text="a:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
entry1 = tk.Entry(frame_input, font=("Arial", 14), width=12, bd=3)
entry1.pack(side=tk.LEFT, padx=10)
entry1.insert(0, "0")

tk.Label(frame_input, text="b:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
entry2 = tk.Entry(frame_input, font=("Arial", 14), width=12, bd=3)
entry2.pack(side=tk.LEFT, padx=10)
entry2.insert(0, "10")

tk.Label(frame_input, text="N:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
entry3 = tk.Entry(frame_input, font=("Arial", 14), width=12, bd=3)
entry3.pack(side=tk.LEFT, padx=10)
entry3.insert(0, "20")

frame_diffs = tk.Frame(main_frame)
frame_diffs.pack(pady=15)

tk.Label(frame_diffs, text="|MX - m|:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
entry_1 = tk.Entry(frame_diffs, font=("Arial", 14), width=15, bg='lightgray', bd=3)
entry_1.pack(side=tk.LEFT, padx=10)

tk.Label(frame_diffs, text="|DX - g|:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
entry_2 = tk.Entry(frame_diffs, font=("Arial", 14), width=15, bg='lightgray', bd=3)
entry_2.pack(side=tk.LEFT, padx=10)

frame_buttons = tk.Frame(main_frame)
frame_buttons.pack(pady=15)

btn_calculate = tk.Button(frame_buttons, text="Рассчитать", 
                         command=calculate_differences, 
                         font=("Arial", 14), width=10, height=2, bd=3)
btn_calculate.pack()

text_frame = tk.Frame(main_frame)
text_frame.pack(fill=tk.BOTH, expand=True)

text_output = tk.Text(text_frame, height=12, width=70, 
                     font=("Consolas", 20),  
                     wrap=tk.WORD, padx=15, pady=15,
                     bd=3, relief=tk.SUNKEN)
text_output.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_output.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
text_output.config(yscrollcommand=scrollbar.set)

root.mainloop()