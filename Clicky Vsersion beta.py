import tkinter as tk
import tkinter.filedialog as fd
import tkinter.messagebox as mb

# --- FUNCIONES DE NAVEGACIÓN ---
def entrar_al_editor():
    pantalla_bienvenida.pack_forget()
    pantalla_editor.pack(fill="both", expand=True)

# --- FUNCIONES DEL EDITOR ---
def seleccionar_video():
    ruta_video = fd.askopenfilename(title="Selecciona un video para Clicky")
    if ruta_video:
        nombre = ruta_video.split("/")[-1]
        texto_estado.config(text="Video actual: " + nombre)
        mb.showinfo("Clicky", "Video cargado con exito")
    else:
        mb.showwarning("Clicky", "No se selecciono ningun video")

def aplicar_efecto():
    mb.showinfo("Efectos", "Configuracion de Brillo y Efecto Blanco/Negro")

def recortar_video():
    mb.showinfo("Recortar", "Herramienta para cortar el video")

def cambiar_tamano():
    mb.showinfo("Tamano", "Elige el tamano del video")

def agregar_audio():
    ruta_audio = fd.askopenfilename(title="Selecciona un audio")
    if ruta_audio:
        nombre_audio = ruta_audio.split("/")[-1]
        mb.showinfo("Audio", "Audio anadido: " + nombre_audio)

def exportar_mp4():
    archivo_guardar = fd.asksaveasfilename(
        title="Guardar video terminado",
        defaultextension=".mp4",
        filetypes=[("Video MP4", "*.mp4")]
    )
    if archivo_guardar:
        nombre_final = archivo_guardar.split("/")[-1]
        mb.showinfo("Exito", "Tu video " + nombre_final + " se guardo en formato MP4")

# --- VENTANA PRINCIPAL ---
ventana = tk.Tk()
ventana.title("Clicky - El Editor Ligero (32-bits)")
ventana.geometry("600x480")

# ==========================================
# PANTALLA 1: BIENVENIDA (FONDO VERDE)
# ==========================================
pantalla_bienvenida = tk.Frame(ventana, bg="#2ECC71")
pantalla_bienvenida.pack(fill="both", expand=True)

titulo_bienvenida = tk.Label(
    pantalla_bienvenida, 
    text="Bienvenido a Clicky", 
    font=("Arial", 20, "bold"), 
    bg="#2ECC71", 
    fg="white"
)
titulo_bienvenida.pack(pady=60)

sub_bienvenida = tk.Label(
    pantalla_bienvenida, 
    text="El editor de video rapido, ligero y para todos.", 
    font=("Arial", 12), 
    bg="#2ECC71", 
    fg="white"
)
sub_bienvenida.pack(pady=10)

btn_comenzar = tk.Button(
    pantalla_bienvenida, 
    text="Abrir Editor ->", 
    font=("Arial", 12, "bold"),
    command=entrar_al_editor,
    bg="white", 
    fg="#2ECC71",
    relief="flat",
    padx=20,
    pady=10
)
btn_comenzar.pack(pady=40)

# ==========================================
# PANTALLA 2: EL EDITOR (FONDO OSCURO)
# ==========================================
pantalla_editor = tk.Frame(ventana, bg="#202020")

# Zona de Vista Previa del Video
pantalla_video = tk.Frame(pantalla_editor, bg="#101010", width=420, height=220)
pantalla_video.pack(pady=15)
pantalla_video.pack_propagate(False)

texto_pantalla = tk.Label(pantalla_video, text="[ Vista Previa del Video ]", fg="white", bg="#101010", font=("Arial", 11))
texto_pantalla.pack(expand=True)

texto_estado = tk.Label(pantalla_editor, text="Ningun video cargado", fg="#AAAAAA", bg="#202020")
texto_estado.pack()

# Boton Importar Video
boton_cargar = tk.Button(
    pantalla_editor, 
    text="[+] Importar Video desde Carpetas", 
    command=seleccionar_video, 
    bg="#4CAF50", 
    fg="white", 
    font=("Arial", 10, "bold")
)
boton_cargar.pack(pady=10)

# BARRA DE HERRAMIENTAS (BOTONES CON SIMBOLOS SEGUROS)
barra_botones = tk.Frame(pantalla_editor, bg="#202020")
barra_botones.pack(pady=10)

btn_cortar = tk.Button(barra_botones, text="-- X --\nRecortar", command=recortar_video, width=10, font=("Arial", 9))
btn_cortar.grid(row=0, column=0, padx=4)

btn_tamano = tk.Button(barra_botones, text="[ | ]\nTamano", command=cambiar_tamano, width=10, font=("Arial", 9))
btn_tamano.grid(row=0, column=1, padx=4)

btn_audio = tk.Button(barra_botones, text="+\nAudio", command=agregar_audio, width=10, font=("Arial", 9))
btn_audio.grid(row=0, column=2, padx=4)

btn_efectos = tk.Button(barra_botones, text="*\nEfectos", command=aplicar_efecto, width=10, font=("Arial", 9))
btn_efectos.grid(row=0, column=3, padx=4)

# BOTON PARA TERMINAR Y GUARDAR EN MP4
btn_guardar = tk.Button(
    pantalla_editor, 
    text="Disk: Terminar y Guardar Video (.mp4)", 
    command=exportar_mp4,
    bg="#008CBA", 
    fg="white", 
    font=("Arial", 11, "bold"),
    pady=5
)
btn_guardar.pack(pady=15)

ventana.mainloop()