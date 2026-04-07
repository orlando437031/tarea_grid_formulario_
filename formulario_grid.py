import tkinter as tk

# Crear ventana
ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("350x200")

# Título
titulo = tk.Label(ventana, text="Registro de Usuario", font=("Arial", 14))
titulo.grid(row=0, column=0, columnspan=2, pady=10)

# Nombre
nombre_label = tk.Label(ventana, text="Nombre:")
nombre_label.grid(row=1, column=0, sticky="e", padx=10, pady=5)

nombre_entry = tk.Entry(ventana)
nombre_entry.grid(row=1, column=1, padx=10, pady=5)

# Email
email_label = tk.Label(ventana, text="Email:")
email_label.grid(row=2, column=0, sticky="e", padx=10, pady=5)

email_entry = tk.Entry(ventana)
email_entry.grid(row=2, column=1, padx=10, pady=5)

# Contraseña
password_label = tk.Label(ventana, text="Contraseña:")
password_label.grid(row=3, column=0, sticky="e", padx=10, pady=5)

password_entry = tk.Entry(ventana, show="*")
password_entry.grid(row=3, column=1, padx=10, pady=5)

# Botón
boton = tk.Button(ventana, text="Registrarse")
boton.grid(row=4, column=0, columnspan=2, pady=15)

# Ejecutar ventana
ventana.mainloop()