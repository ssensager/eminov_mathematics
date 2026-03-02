import tkinter as tk
import random

def calculate_differences():
    text_output.delete(1.0, tk.END)
    a = float(entry1.get())
    e = float(entry2.get())
    N = int(entry3.get())

    MX = a
    DX = e**2

    total_sum, total_sum_sq = generate_values(a, e, N)
    print(f"Теоретические значения: MX={MX:.6f}, DX={DX:.6f}")

    m = total_sum / N
    g = total_sum_sq / N - m**2

    d1 = abs(MX - m)
    d2 = abs(DX - g)
    
    entry_1.delete(0, tk.END)
    entry_1.insert(0, f"{d1:.6f}")
    
    entry_2.delete(0, tk.END)
    entry_2.insert(0, f"{d2:.6f}")
        

def generate_values(a, e, N):
    total_sum = 0
    total_sum_sq = 0
    numbers_per_line = 7
    line_numbers = []
    
    for i in range(N):
        sum_r = 0
        for j in range(12):
            u = random.random()
            sum_r += u
        x_k = sum_r - 6
        x_k *= e
        x_k += a
        
        line_numbers.append(f"{x_k:.6f}")
        
        if (len(line_numbers) == numbers_per_line or i == 21-1) and i < 21:
            line_text = "   ".join(line_numbers)
            text_output.insert(tk.END, line_text + "\n")
            line_numbers = []
        
        total_sum += x_k
        total_sum_sq += x_k**2
    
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

tk.Label(frame_input, text="e:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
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