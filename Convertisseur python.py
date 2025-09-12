import tkinter as tk


def fahrenheit_to_celsius():

    t = float(entry_temp.get())
    c = (t-32) * 5/9

    lbl_resultat.config(text=f"{t} °F = {c:.2f} °C")


Thermometer = tk.Tk()
Thermometer.title("Convertisseur de température")
Thermometer.resizable(False,False)

frm_entry = tk.Frame(Thermometer)
frm_entry.grid(row=0, column=0, padx=10)

entry_temp = tk.Entry(frm_entry, width=10)
entry_temp.grid(row=0, column=0, sticky="e")

lbl_temp = tk.Label(frm_entry, text=("\N{DEGREE FAHRENHEIT}"))
lbl_temp.grid(row=0, column=1, sticky="w")

btn_convert = tk.Button(Thermometer, text="\N{BLACK RIGHTWARDS ARROW}", command=fahrenheit_to_celsius)
btn_convert.grid(row=0, column=1, pady=10)

lbl_resultat = tk.Label(Thermometer, text="\N{DEGREE CELSIUS}")
lbl_resultat.grid(row=0, column=2, padx=10)

Thermometer.mainloop()
