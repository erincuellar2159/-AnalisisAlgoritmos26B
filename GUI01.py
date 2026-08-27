import tkinter as tk 
import matplotlib.pyplot as plt

x = [3,4,5,6,7]
y = [10,11,14,16,18]

#plt.plot(x,y)
plt.scatter(x,y)
#plt.bar(x,y)
plt.title("mi ptimera grafica")
plt.xlabel("eje x")
plt.xlabel("eje y")
plt.show()
'''
def saludar():
    nombre = entrada.get().strip()
    if not nombre:
        nombre = "Erin"
    lbl.config(text=f"hola compa, {nombre}")

root = tk.Tk()
root.title("saludos")
root.geometry("516x516")

lbl = tk.Label(root, text="Eh compa, escribe tu nombre y preciona el boton",foreground="lightblue", background="Gray")
lbl.pack(pady=20)

entrada = tk.Entry(root, foreground= "darkblue")
entrada.pack(pady=10)

bot = tk.Button(root, text="saludos",command=saludar, background="Gray", foreground="lightblue")
bot.pack(pady=50)


root.mainloop()
'''

