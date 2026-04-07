import tkinter as tk

# Crear ventana
ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("300x250")

# Título
titulo = tk.Label(ventana, text="Registro de Usuario")
titulo.pack(pady=10)

# Campo nombre
nombre_label = tk.Label(ventana, text="Nombre")
nombre_label.pack()

nombre_entry = tk.Entry(ventana)
nombre_entry.pack()

# Campo email
email_label = tk.Label(ventana, text="Email")
email_label.pack()

email_entry = tk.Entry(ventana)
email_entry.pack()

# Campo contraseña
password_label = tk.Label(ventana, text="Contraseña")
password_label.pack()

password_entry = tk.Entry(ventana, show="*")
password_entry.pack()

# Botón
boton = tk.Button(ventana, text="Registrarse")
boton.pack(pady=10)

# Ejecutar ventana
ventana.mainloop()