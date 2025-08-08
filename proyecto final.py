import tkinter as tk
import time #para medir el tiempo de juego
import random #utilizado para realizar obstaculos
import json # utilizar lineas de javascript
import os #proporciona funciones para interactuar con el sistema operativo. Permite realizar diversas tareas relacionadas con el sistema, como manipular archivos y directorios

PERFILES_FILE = "perfiles.json" #variable de almacenamiento de datos

class Vehiculo:              #crea la clase para definir opciones de juego
    def __init__(self, tipo): #metodo que define la inicializacion de atributos
        if tipo == "moto":  #
            self.velocidad = 10 #define y guarda el adtributo de velocidad de movimiento
            self.vida = 1 #define y guarda la cantidad de choques puede tener cada parametro    
            self.movilidad = 10 
            self.color = "green"
        elif tipo == "auto":
            self.velocidad = 7
            self.vida = 2
            self.movilidad = 7
            self.color = "blue"
        elif tipo == "camioneta":
            self.velocidad = 4
            self.vida = 3
            self.movilidad = 4
            self.color = "black"
        self.tipo = tipo #guarda los adtributos de los parametros para despues

class JuegoCarros:  # crea nueva clase para crear eñ menu
    def __init__(self, root): #define la variable de ventana principal
        self.root = root   #crea la ventana principal y guarda para usarlo en todos los metodos
        self.root.title("Juego de Carros") # crea el titulo de la de la ventana
        self.canvas = tk.Canvas(root, width=400, height=600, bg="gray") # crea el area visual donde se desarrollara el juego, las dimenciones y color
        self.canvas.pack() # coloca el area de juego en la ventana creada

        self.perfil = None   #se crean los datos vacios a llenar al iniciar partida
        self.vehiculo = None
        self.inicio = None
        self.vidas = 0

        self.obstaculos = [] #donde se almacenan los obstaculos de la pista
        self.jugador = None
        self.mover_izquierda = False # variables booleanas para detectar las teclas precionadas 
        self.mover_derecha = False

        self.velocidad_obstaculos = 5 #controla la velocidad de los obstaculos
        self.mostrar_menu() # muestra la ventana con todos los metodos para la creacion de perfiles y seleccion de autos

    def mostrar_menu(self):
        self.menu_frame = tk.Frame(self.root)  #almacena y crea los widgets del menu para interactuar con el
        self.menu_frame.place(relx=0.5, rely=0.5, anchor="center") #permite especificar los datos, centra los widgets en la ventana

        tk.Label(self.menu_frame, text="Nombre del perfil:").pack() #pone el texto que aparecera en la ventana
        self.nombre_entry = tk.Entry(self.menu_frame) #pone el recuadro interactivo del ususario
        self.nombre_entry.pack() #vincula el texto con la ventana interactiva

        tk.Label(self.menu_frame, text="Tipo de vehículo:").pack() #texto del siguiente inetractivo
        self.tipo_var = tk.StringVar() #alamcena valores seleccionados
        self.tipo_var.set("auto") #seleccion predeterminada 
        tk.OptionMenu(self.menu_frame, self.tipo_var, "moto", "auto", "camioneta").pack() #abre el menu de seleccion de vehiculo

        tk.Button(self.menu_frame, text="Iniciar Juego", command=self.iniciar_juego).pack() #crea el boton de accion que llama al metodo iniciar juego

        if os.path.exists(PERFILES_FILE): #verifica la existencia del archivo para almacenar perfiles
            with open(PERFILES_FILE, "r") as f:  #abre el archivo para su lectura
                perfiles = json.load(f) #lee los datos para mostarlos en python

            if perfiles:
                historial = tk.Text(self.menu_frame, height=10, width=40) #crea el area donde se almacenara el historial de perfiles en la ventana
                historial.pack(pady=10) 
                historial.insert(tk.END, "Perfiles guardados:\n\n") #inserta el texto
                for nombre, partidas in perfiles.items(): #rango de datos a almacenar
                    for partida in partidas:
                        historial.insert(tk.END, f"{nombre} - {partida['vehiculo']} - {partida['tiempo']} s\n")
                historial.config(state="disabled")

    def iniciar_juego(self):
        nombre = self.nombre_entry.get().strip() #obtiene el nombre del campo interactivo
        if not nombre:
            return  #no permite iniciar el juego sin nombre

        tipo = self.tipo_var.get() #actualiza los valores seleccionados
        self.perfil = nombre
        self.vehiculo = Vehiculo(tipo)
        self.vidas = self.vehiculo.vida
        self.menu_frame.destroy() #elimina el menu para abrir el espacio de juego

        # Usamos el color del vehículo
        self.jugador = self.canvas.create_rectangle(180, 500, 220, 540, fill=self.vehiculo.color) #crea nuestro vehiculo vasado en las caracteristicas seleccionadas
        self.inicio = time.time() #inicia el conteo de tiempo en partida
        self.canvas.focus_set() #actualiza a las acciones dadas por las teclas
        self.canvas.bind("<KeyPress>", self.presionar_tecla) #vincula la precion de teclas, con la funsion mover.inquierda con false y true
        self.canvas.bind("<KeyRelease>", self.soltar_tecla)
        self.actualizar()

    def presionar_tecla(self, e):
        if e.keysym == "Left":
            self.mover_izquierda = True
        elif e.keysym == "Right":
            self.mover_derecha = True

    def soltar_tecla(self, e):
        if e.keysym == "Left":
            self.mover_izquierda = False
        elif e.keysym == "Right":
            self.mover_derecha = False

    def actualizar(self):    #define el metodo actualizar para tener un registro a tiempo real de la partida
        tiempo_actual = time.time() - self.inicio #mide el tiempo de partida
        self.velocidad_obstaculos = 5 + int(tiempo_actual // 20)#actualiza la velocidad de obstaculos cada 20 segundos en partida

        if self.mover_izquierda:
            self.canvas.move(self.jugador, -self.vehiculo.movilidad, 0)#mueve los sprits del vehiculo
        if self.mover_derecha:
            self.canvas.move(self.jugador, self.vehiculo.movilidad, 0)

        if random.randint(1, 20) == 1: #crea obstaculos aleatoriamente de 1 a 20, crea la posibilidad de crear mas obstaculos cuando el valor es ==1
            x = random.randint(0, 360)#crea la pocision del obstaculo
            obs = self.canvas.create_rectangle(x, 0, x + 40, 40, fill="red") #color y dimencion del obstaculo
            self.obstaculos.append(obs) #agrega los nuevos obtaculos

        for obs in self.obstaculos:
            self.canvas.move(obs, 0, self.velocidad_obstaculos) #crea el movimiento de los obstaculos

        px1, py1, px2, py2 = self.canvas.coords(self.jugador) #deteccion de coliciones
        for obs in self.obstaculos[:]:
            ox1, oy1, ox2, oy2 = self.canvas.coords(obs)
            if px1 < ox2 and px2 > ox1 and py1 < oy2 and py2 > oy1:
                self.vidas -= 1 #la colucuin elimina una vida
                self.canvas.delete(obs) #al colicionar se elimina el obstaculo
                self.obstaculos.remove(obs) 
                if self.vidas <= 0: #si las vidas son menores o igual a cero se termina el juego
                    self.fin_juego()
                    return

        for obs in self.obstaculos[:]:
            if self.canvas.coords(obs)[1] > 600: #rango a eliminar los obstaculos 
                self.canvas.delete(obs)
                self.obstaculos.remove(obs) #elimina los sprits y obstaculos de la ventana 

        self.root.after(50, self.actualizar)

    def fin_juego(self): #define el metodo de final
        duracion = round(time.time() - self.inicio, 2) #mide el tiempo de juego
        self.guardar_perfil(duracion) #guarda el tiempo de partida en el perfil
        self.canvas.create_text(200, 300, text=f"¡Fin del juego!\nDuración: {duracion} s", fill="white", font=("Arial", 18)) #cra un texto de fin de juego con la informacion de la partida
        self.canvas.unbind("<KeyPress>")
        self.canvas.unbind("<KeyRelease>")#desactiva las funciones del teclado en el juego
        boton_menu = tk.Button(self.root, text="Volver al Menú",
                           command=self.volver_menu)
        boton_menu.place(relx=0.5, rely=0.6, anchor="center")
        self.boton_menu = boton_menu

    def volver_menu(self):
        self.canvas.delete("all")# Limpiar los obstáculos
        self.obstaculos.clear()

    #Eliminar el botón del menú
        if hasattr(self, "boton_menu"): #revisa si el objeto tiene un adtrubuto asignado en este caso boton_menu = tk.Button(self.root, text="Volver al Menú
            self.boton_menu.destroy() #elimina el boton de volver 

    # Volver a mostrar el menú principal
            self.mostrar_menu()

    def guardar_perfil(self, duracion): #crea el metodo para almacenar perfiles
        if os.path.exists(PERFILES_FILE):  #revisa si el archivo de guardado existe 
            with open(PERFILES_FILE, "r") as f: #abre el archivo de perfiles
                perfiles = json.load(f) #lee el texto y transforma los datos del objeto a json y viceversa
        else:
            perfiles = {}

        if self.perfil not in perfiles: #si no, crea una lista de perfiles 
            perfiles[self.perfil] = []

        perfiles[self.perfil].append({   #agrega los datos de las partidas a la lista
            "vehiculo": self.vehiculo.tipo,
            "tiempo": duracion
        })

        with open(PERFILES_FILE, "w") as f:
            json.dump(perfiles, f, indent=4) #transforma los datos del obejto y perfil en textos de json

# Ejecutar
root = tk.Tk() #ejecuta la ventana principal
juego = JuegoCarros(root)  #inicia el juego
root.mainloop() #mantiene la ventana abierta


