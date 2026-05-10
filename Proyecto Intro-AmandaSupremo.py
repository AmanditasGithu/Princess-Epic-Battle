import tkinter as tk
from PIL import Image, ImageTk
from tkinter import font
import pygame #Sonido
import json #Biblioteca para guardar data
import os #Interactuar con el sistema
import random #Para que el hollow genere personajes random
root = tk.Tk()
root.title("Princess Epic Battle") #Start Opening Screen
root.attributes("-fullscreen",True)
anchopantalla = root.winfo_screenwidth()
largopantalla = root.winfo_screenheight()
canvas = tk.Canvas(root, width= anchopantalla, height=largopantalla, bg="#EF9DC4", highlightthickness=0)
canvas.pack() 
canvas.create_rectangle(970, 470, 30, 30, fill="#E8BBD0", outline="")
happyfontUwU= font.Font(family="Harrington",size=20, weight="bold", slant= "italic")
marcoinicio=Image.open("Pantallainicio.png") #Esta secuencia la uso para poner imagenes(14,15,16)
marcoconfig=marcoinicio.resize((anchopantalla, largopantalla),Image.NEAREST)
fotomarco=ImageTk.PhotoImage(marcoconfig)
imageny= anchopantalla//2 #Estoy viendo si puedo colocar la imagen en el medio
imagenx= largopantalla//2
#canvas.create_image(imageny, imagenx, image=fotomarco)
#canvas.image = fotomarco
root.bind("<Escape>", lambda e: root.destroy()) #Esc para salir de pantalla

#Botones
BotonAvatar = tk.Button(root, text= "Avatar", font= happyfontUwU,fg= "brown") #Para botones TKinter uso bg y no fill, fill es para imagenes
#canvas.create_window(imagenx+330, imageny-300, window=BotonAvatar, width=200, height=50)
BotonPersonajes = tk.Button(root, text= "Personajes", font= happyfontUwU,fg= "brown")
#canvas.create_window(imagenx+330, imageny-230, window=BotonPersonajes, width=200, height=50)
BotonHistoria = tk.Button(root, text= "Historia", font= happyfontUwU,fg= "brown")
#canvas.create_window(imagenx+330, imageny-160, window=BotonHistoria, width=200, height=50)
BotonInicio= tk.Button(root, text= "Inicio", font= happyfontUwU,fg= "Purple")
#canvas.create_window(imagenx+330, imageny-90, window=BotonInicio, width=200, height=50)

def pantallaInicio():
    canvas.delete("all")
    canvas.create_image(imageny, imagenx, image=fotomarco)
    canvas.image = fotomarco
    canvas.create_window(imagenx+330, imageny-300, window=BotonAvatar, width=200, height=50)
    canvas.create_window(imagenx+330, imageny-230, window=BotonPersonajes, width=200, height=50)
    canvas.create_window(imagenx+330, imageny-160, window=BotonHistoria, width=200, height=50)
    canvas.create_window(imagenx+330, imageny-90, window=BotonInicio, width=200, height=50)
    canvas.create_window(anchopantalla-80,80, window=BotonMusica)

#Boton musica
pygame.mixer.init()
pygame.mixer.music.load("JtaimeJtaime.mp3")
musica=False #Saber si la musica prende o para
def controlmusica(): #Todo este codigo es para darle play a la musica 
    global musica #Global me cambia una variable desde fuera
    if musica== False:
        pygame.mixer.music.play(-1) #La musica no se detiene
        musica=True
        print ('Song Play')
    else:
        pygame.mixer_music.stop()
        musica=False
        print('MusicStop')

Musicicono=Image.open("Musicboton.png")
Musicicono=Musicicono.resize((50,50),Image.NEAREST)
fotomusic=ImageTk.PhotoImage(Musicicono)
BotonMusica = tk.Button(root, image=fotomusic, command= controlmusica, relief="flat")
canvas.create_window(anchopantalla -80, 80, window=BotonMusica)

#Pantalla de Avatares
Fondoavatar=Image.open("Marco de seleccion.png")
Fondoavatar=Fondoavatar.resize((anchopantalla, largopantalla),Image.NEAREST)  #Lo pongo afuera de la funcion
FondoImage = ImageTk.PhotoImage(Fondoavatar) #FondoImage es la imagen que Tkinter reconoce pues ya fue procesada
def pantallaAvatar(): 
    canvas.delete ("all") #Para que no me abra otra pantalla 
    canvas.create_image(0,0,image=FondoImage, anchor="nw") 
    canvas.image = FondoImage 
BotonAvatar.config(command=pantallaAvatar)
def pantallaHistoria():
    canvas.delete ("all")
    canvas.create_image(0,0,image=FondoImage, anchor="nw")
    canvas.image = FondoImage
    canvas.create_text(
        anchopantalla//2,
        100,
        text="PRINCESS EPIC BATTLE",
        font=("Harrington", 50,"bold"),
        fill= "pink"
    )
    historia_texto= (
        "Las princesas y guerreras de Disney han vivido siempre en armonía hasta que un fatalítico día unos seres abstractos llamados 'Hollows' poseyeron sus mentes y las hicieron luchar entre sí por el título de la Princesa Suprema.Vannelope,Eva y Lilo fueron las únicas sin sufrir los efectos, juntas se aliaron y buscaron 3 guerreras más para apoyar a su causa. ¿Es posible vencer? /Amanda Villalobos/Mi primer proyecto progra"
    )
    canvas.create_rectangle(
        anchopantalla//4, 200, 
        (anchopantalla//4) * 3, largopantalla - 150, 
        fill="white", stipple="gray50"
    )
    canvas.create_text(
        anchopantalla // 2, 
        largopantalla // 2 - 20, 
        text=historia_texto, 
        font=("Harrington", 18), 
        fill="black", 
        justify="center", 
        width=anchopantalla // 2
    )
    botonBackHistoria = tk.Button(
        root, 
        text="⬅ Go Back", 
        font=happyfontUwU, 
        bg="#FFB6C1", 
        command=pantallaInicio # Llama a la función que redibuja el inicio
    )
    canvas.create_window(150, 60, window=botonBackHistoria)

BotonHistoria.config(command=pantallaHistoria)
def pantallaPersonajes():
    canvas.delete ("all")
    canvas.create_image(0,0,image=FondoImage, anchor="nw") #Northwest para que se emplie desde la esquina
    canvas.image = FondoImage
BotonPersonajes.config(command=pantallaPersonajes)
#AvataresSeleccion-Diccionarios de primeros Avatares
statsAvatares= {
    "Vanellope Von Schweetz":{
        "Ataque":60,
        "Defensa":40,
        "Magia": 90,
        "HP":100,
        "Desc": "Dulce glitch",
        "Pelicula":"Wreck-it Ralph"
    },

    "Eva":{
        "Ataque":90,
        "Defensa":60,
        "Magia": 20,
        "HP":100,
        "Desc": "Humanidad artificial",
        "Pelicula": "Wall-E"
    },
    "Lilo":{
        "Ataque":50,
        "Defensa":70,
        "Magia": 40,
        "HP":100,
        "Desc": "Defensa intergaláctica",
        "Pelicula": "Lilo & Stitch"
    },
"Elsa":{
        "Ataque":45,
        "Defensa":40,
        "Magia": 90,
        "HP":100,
        "Desc": "Libre Soy",
        "Pelicula": "Frozen"
},
"Ariel":{
        "Ataque":60,
        "Defensa":40,
        "Magia": 90,
        "HP":100,
        "Desc": "La armonía de los 7 mares",
        "Pelicula": "The Little Mermaid"
},
"Rapunzel":{
        "Ataque":70,
        "Defensa":50,
        "Magia": 90,
        "HP":100,
        "Desc": "Luces en el cielo",
        "Pelicula": "Tangled"
},
"Pocahontas":{
        "Ataque":80,
        "Defensa":40,
        "Magia": 50,
        "HP":100,
        "Desc": "Encanto del bosque",
        "Pelicula": "Pocahontas"
},
"Cenicienta":{
        "Ataque":40,
        "Defensa":20,
        "Magia": 70,
        "HP":100,
        "Desc": "Patada de Medianoche",
        "Pelicula": "Cinderella"
},
"Anna":{
        "Ataque":30,
        "Defensa":70,
        "Magia": 10,
        "HP":100,
        "Desc": "Primavera de Arendelle",
        "Pelicula": "Frozen"
},
"Bella":{
        "Ataque":50,
        "Defensa":88,
        "Magia": 20,
        "HP":100,
        "Desc": "De bestias y libros",
        "Pelicula": "Beauty & the Beast"
},
"Aurora":{
        "Ataque":10,
        "Defensa":60,
        "Magia": 40,
        "HP":100,
        "Desc": "Sueño eterno",
        "Pelicula": "Sleeping Beauty"
},
"Blancanieves":{
        "Ataque":10,
        "Defensa":54,
        "Magia": 30,
        "HP":100,
        "Desc": "Dulce beso mortal",
        "Pelicula": "Snowhite & the 7 dwarves"
},
"Tiana":{
        "Ataque":10,
        "Defensa":65,
        "Magia": 50,
        "HP":100,
        "Desc": "Sabor familiar",
        "Pelicula": "Princess and the Frog"
},
"Fa Mulan":{
        "Ataque":95,
        "Defensa":65,
        "Magia": 10,
        "HP":100,
        "Desc": "Libertadora Oriental",
        "Pelicula": "Mulan"
},
"Kida":{
        "Ataque":67,
        "Defensa":55,
        "Magia": 25,
        "HP":100,
        "Desc": "Guerrera de Atlantis",
        "Pelicula": "Atlantis:The Lost Empire"
},
"Merida":{
        "Ataque":80,
        "Defensa":70,
        "Magia": 30,
        "HP":100,
        "Desc": "Arco rebelde",
        "Pelicula": "Brave"
},
"Jasmin":{
        "Ataque":65,
        "Defensa":65,
        "Magia": 55,
        "HP":100,
        "Desc": "3 deseos",
        "Pelicula": "Aladdin"
},
"TinkerBell":{
        "Ataque":60,
        "Defensa":65,
        "Magia": 60,
        "HP":100,
        "Desc": "Campanita",
        "Pelicula": "TinkerBell"
}
}
xstats=anchopantalla-250
ystats=largopantalla//2
def CuadroStats(nombre_personajes): 
    canvas.delete("Stats")
    datos=statsAvatares[nombre_personajes]#Obtengo datos del diccionario
    canvas.create_text(xstats, ystats-100, text=f"{nombre_personajes}\n{datos['Pelicula'], datos['Desc']}", font=("Harrington", 14, "bold"), fill="black", tag="Stats")
    canvas.create_rectangle(xstats-100,ystats-40, xstats-100+datos["Ataque"], ystats-25, fill="magenta", tag="Stats")
    canvas.create_text(xstats-130, ystats-32, text="ATK", fill="blue", tag="Stats")
    canvas.create_rectangle(xstats-100, ystats, xstats-100+datos["Defensa"],ystats+15,fill="yellow", tag="Stats")
    canvas.create_text(xstats-130, ystats+8, text="DEF", fill="blue", tag="Stats")
    canvas.create_rectangle(xstats-100, ystats+40, xstats-100+datos["Magia"],ystats+55,fill="purple", tag="Stats")
    canvas.create_text(xstats-130, ystats+48, text="MAG", fill="blue", tag="Stats")

LeaderboardFile="leaderboard.json" #Funcion para la tabla de puntajes
def cargarleaderboard():
    if not os.path.exists(LeaderboardFile):
        return []
    try:
        with open(LeaderboardFile, "r") as f:
            return json.load(f)
    except:
        return []


def guardarleaderboard(data):
    with open(LeaderboardFile,"w") as f:
        json.dump(data,f,indent=4)

def agregarpuntaje(nombre,puntaje):
    data=cargarleaderboard()
    data.append({"Nombre":nombre, "Puntaje":puntaje})

    data=sorted(data, key=lambda x: x["Puntaje"],reverse=True) #Ordena los puntajes de mayor a menor
    data=data[:5]#De la lista solo agarra los primeros 5
    guardarleaderboard(data)


def mostrarleaderboard():
    canvas.delete("leader")
    data=cargarleaderboard()
    y=100

    canvas.create_text(anchopantalla-250,60, text="Leaderboard", font=("Harrington", 16, "bold"), fill="black", tag="leader")
    for i, jugador in enumerate(data):

        texto=f"{i+1}.{jugador["Nombre"]}-{jugador["Puntaje"]}"

        canvas.create_text(anchopantalla-250,y,text=texto,fill="black", font=('Harrington',12),tag="leader")
        y+=30
ImagenVanellope=Image.open("Vanellope.png")
imagenVane=ImagenVanellope.resize((150, 150),Image.NEAREST)
fotoVane=ImageTk.PhotoImage(imagenVane)

ImagenEva=Image.open("Eva.png")
imagenEvaWalee=ImagenEva.resize((150, 150),Image.NEAREST)
fotoEva=ImageTk.PhotoImage(imagenEvaWalee)

ImagenLilo=Image.open("Lilo stitch.png")
imagenLiloStitch=ImagenLilo.resize((150, 150),Image.NEAREST)
fotoLilo=ImageTk.PhotoImage(imagenLiloStitch)

ImagenElsa=Image.open("Elsa.png")
imagenElsaFrozen=ImagenElsa.resize((150, 150),Image.NEAREST)
fotoElsa=ImageTk.PhotoImage(imagenElsaFrozen)

ImagenMerida=Image.open("Merida.png")
imagenMeridaBrave=ImagenMerida.resize((150, 150),Image.NEAREST)
fotoMerida=ImageTk.PhotoImage(imagenMeridaBrave)

ImagenJasmin=Image.open("Jasmin.png")
imagenJasminAla=ImagenJasmin.resize((150, 150),Image.NEAREST)
fotoJasmin=ImageTk.PhotoImage(imagenJasminAla)

ImagenAriel=Image.open("Ariel.png")
imagenArielsirena=ImagenAriel.resize((150, 150),Image.NEAREST)
fotoAriel=ImageTk.PhotoImage(imagenArielsirena)

ImagenKida=Image.open("Kida.png")
imagenKidaAtla=ImagenKida.resize((150, 150),Image.NEAREST)
fotoKida=ImageTk.PhotoImage(imagenKidaAtla)

ImagenAnna=Image.open("Anna.png")
imagenAnnaFrozen=ImagenAnna.resize((150, 150),Image.NEAREST)
fotoAnna=ImageTk.PhotoImage(imagenAnnaFrozen)

ImagenAurora=Image.open("Aurora.png")
ImagenAuroraSP=ImagenAurora.resize((150, 150),Image.NEAREST)
fotoAurora=ImageTk.PhotoImage(ImagenAuroraSP)

ImagenRapunzel=Image.open("Rapunzel.png")
ImagenRapunzelTang=ImagenRapunzel.resize((150, 150),Image.NEAREST)
fotoRapunzel=ImageTk.PhotoImage(ImagenRapunzelTang)

ImagenPocahontas=Image.open("Pocahontas.png")
ImagenPocahontasPoca=ImagenPocahontas.resize((150, 150),Image.NEAREST)
fotoPocahontas=ImageTk.PhotoImage(ImagenPocahontasPoca)

ImagenMulan=Image.open("Mulan.png")
ImagenMulanLuma=ImagenMulan.resize((150, 150),Image.NEAREST)
fotoMulan=ImageTk.PhotoImage(ImagenMulanLuma)

ImagenCenicienta=Image.open("Cenicienta.png")
ImagenCenicientaCe=ImagenCenicienta.resize((150, 150),Image.NEAREST)
fotoCenicienta=ImageTk.PhotoImage(ImagenCenicientaCe)

ImagenTinkerBell=Image.open("Tinker.png")
ImagenTinkerBellCamp=ImagenTinkerBell.resize((150, 150),Image.NEAREST)
fotoTinkerBell=ImageTk.PhotoImage(ImagenTinkerBellCamp)

ImagenBlancanieves=Image.open("Blancanieves.png")
ImagenBlancanievesDw=ImagenBlancanieves.resize((150, 150),Image.NEAREST)
fotoBlancanieves=ImageTk.PhotoImage(ImagenBlancanievesDw)

ImagenBella=Image.open("Bella.png")
ImagenBellaBeau=ImagenBella.resize((150, 150),Image.NEAREST)
fotoBella=ImageTk.PhotoImage(ImagenBellaBeau)

ImagenTiana=Image.open("Tiana.png")
ImagenTianaPr=ImagenTiana.resize((150, 150),Image.NEAREST)
fotoTiana=ImageTk.PhotoImage(ImagenTianaPr)

personajes=[
    ("Vanellope Von Schweetz", fotoVane),
    ("Eva", fotoEva),
    ("Lilo", fotoLilo)
]

avatarSeleccionado = None
def seleccionarAvatar(nombre):
    global avatarSeleccionado
    avatarSeleccionado = nombre
    print("Avatar Seleccionado:", avatarSeleccionado)
    canvas.delete("avatar")
    canvas.create_text(
        anchopantalla//2,
        largopantalla-50,
        text=f"Avatar Seleccionado: {nombre}",
        fill="black",
        font=("Harrington",18,"bold"),
        tag="avatar"
    )

insertname= None
def pantallaAvatar():
    print("Pantalla de Avatares cargada")
    canvas.delete("all")

    canvas.create_image(0,0, image=FondoImage, anchor="nw")
    canvas.image=FondoImage
    canvas.create_text(anchopantalla//2,120, text="Escoge tu personaje", fill="#2821ee", font=("Harrington", 70, "bold"))
    
    botones=[]  #Referencias
    xinicial=anchopantalla//2
    espacio=200
    posiciones=[-espacio,0,espacio]

    for i,(nombre,imagen) in enumerate(personajes):
        x= xinicial+posiciones[i]
        y= largopantalla//2

        boton =tk.Button(
            root, image=imagen, command=lambda n=nombre:[CuadroStats(n),seleccionarAvatar(n)]
    )
        boton.image=imagen 
        botones.append(boton)
        canvas.create_window(x,y,window=boton)
    canvas.botones=botones
    botonBack = tk.Button(
        root,
        text="← Go Back",
        font=happyfontUwU,
        command=pantallaInicio
    )
    canvas.create_window(120,60,window=botonBack)
    canvas.botonBack= botonBack #Me aseguro de que no se me vaya la funcion
    insertname= tk.Entry(root, font=("Harrington", 20))
    canvas.create_window(anchopantalla//2,largopantalla-100, window=insertname, width=200)


BotonAvatar.config(command=pantallaAvatar)
BotonInicio.config(command=pantallaInicio)

def savename():
    nombre= insertname.get() #Obtiene el dato y lo guarda
    if nombre.strip()=="":
        return
    puntaje =100
    agregarpuntaje(Nombre, Puntaje)
    mostrarleaderboard()
    insertname.delete(0,tk.END)
guardarnom=tk.Button(root, text="Guardar", command=savename)
canvas.create_window(anchopantalla//2+150, largopantalla-100, window=guardarnom)
canvas.savename= savename
canvas.guardarnom = guardarnom
mostrarleaderboard()

pantallaInicio()
statsOtrosPersonajes={
    "Elsa":{
        "Ataque":45,
        "Defensa":40,
        "Magia": 90,
        "HP":100,
        "Desc": "Libre Soy",
        "Pelicula": "Frozen"
},
"Ariel":{
        "Ataque":60,
        "Defensa":40,
        "Magia": 90,
        "HP":100,
        "Desc": "La armonía de los 7 mares",
        "Pelicula": "The Little Mermaid"
},
"Rapunzel":{
        "Ataque":70,
        "Defensa":50,
        "Magia": 90,
        "HP":100,
        "Desc": "Luces en el cielo",
        "Pelicula": "Tangled"
},
"Pocahontas":{
        "Ataque":80,
        "Defensa":40,
        "Magia": 50,
        "HP":100,
        "Desc": "Encanto del bosque",
        "Pelicula": "Pocahontas"
},
"Cenicienta":{
        "Ataque":40,
        "Defensa":20,
        "Magia": 70,
        "HP":100,
        "Desc": "Patada de Medianoche",
        "Pelicula": "Cinderella"
},
"Anna":{
        "Ataque":30,
        "Defensa":70,
        "Magia": 10,
        "HP":100,
        "Desc": "Primavera de Arendelle",
        "Pelicula": "Frozen"
},
"Bella":{
        "Ataque":50,
        "Defensa":88,
        "Magia": 20,
        "HP":100,
        "Desc": "De bestias y libros",
        "Pelicula": "Beauty & the Beast"
},
"Aurora":{
        "Ataque":10,
        "Defensa":60,
        "Magia": 40,
        "HP":100,
        "Desc": "Sueño eterno",
        "Pelicula": "Sleeping Beauty"
},
"Blancanieves":{
        "Ataque":10,
        "Defensa":54,
        "Magia": 30,
        "HP":100,
        "Desc": "Dulce beso mortal",
        "Pelicula": "Snowhite & the 7 dwarves"
},
"Tiana":{
        "Ataque":10,
        "Defensa":65,
        "Magia": 50,
        "HP":100,
        "Desc": "Sabor familiar",
        "Pelicula": "Princess and the Frog"
},
"Fa Mulan":{
        "Ataque":95,
        "Defensa":65,
        "Magia": 10,
        "HP":100,
        "Desc": "Libertadora Oriental",
        "Pelicula": "Mulan"
},
"Kida":{
        "Ataque":67,
        "Defensa":55,
        "Magia": 25,
        "HP":100,
        "Desc": "Guerrera de Atlantis",
        "Pelicula": "Atlantis:The Lost Empire"
},
"Merida":{
        "Ataque":80,
        "Defensa":70,
        "Magia": 30,
        "HP":100,
        "Desc": "Arco rebelde",
        "Pelicula": "Brave"
},
"Jasmin":{
        "Ataque":65,
        "Defensa":65,
        "Magia": 55,
        "HP":100,
        "Desc": "3 deseos",
        "Pelicula": "Aladdin"
},
"TinkerBell":{
        "Ataque":60,
        "Defensa":65,
        "Magia": 60,
        "HP":100,
        "Desc": "Campanita",
        "Pelicula": "TinkerBell"
}
}
otrospersonajes=[
    ("Elsa", fotoElsa),
    ("Merida", fotoMerida),
    ("Ariel", fotoAriel),
    ("Kida", fotoKida),
    ("Anna", fotoAnna),
    ("Aurora", fotoAurora),
    ("Rapunzel", fotoRapunzel),
    ("Pocahontas", fotoPocahontas),
    ("Cenicienta", fotoCenicienta),
    ("Fa Mulan", fotoMulan),
    ("TinkerBell", fotoTinkerBell),
    ("Blancanieves", fotoBlancanieves),
    ("Bella", fotoBella),
    ("Tiana", fotoTiana),
    ("Jasmin", fotoJasmin)
]
imagenesPersonajes = dict(otrospersonajes)


##########Seccion recursividad combativa#######################



todosPersonajes = [nombre for nombre, imagen in otrospersonajes]  #Esto lo hago para obtener la variable, no la imagen y jugar solo con esto en recursividad. Le pregunte a Gemini
equipoHollow=[] #es una variable global
koJugador=[]
koHollow=[]
personajeDePlayer =None
personajeDeHollow= None
def generarEquipoHollow(): #funcion para que el Hollow agarre personajes random
    global equipoHollow
    disponibles=[]
    for personaje in todosPersonajes:
        if personaje not in equipoJugador:
            disponibles.append(personaje)
    equipoHollow = random.sample(disponibles, 3) #Me dice que el Hollow solo puede agarrar cualesquiera 3 bichos si solo si no los tiene el player
    print ("Equipo Hollow:", equipoHollow)




#########Seccion para recursividad combativa (en este apartado hice una pauta para recursividad, por eso no esta en orden las variables, lo puse despues)###########
batallaTerminada=False
todosPersonajes = [nombre for nombre, imagen in otrospersonajes]
equipoHollow=[]



equipoJugador=[] #Seleccionar los personajes funcion
def seleccionarPersonajes(nombre):
    if nombre not in equipoJugador and len (equipoJugador)<3:
        equipoJugador.append(nombre)
        print("Tu equipo:",equipoJugador)
        canvas.delete("equipo")
        texto="Tus luchadoras:"+",".join(equipoJugador)
        canvas.create_text(
            anchopantalla//2,
            largopantalla-50,
            text=texto,
            fill="black",
            font=("Harrington",18,"bold"),
            tag="equipo"
        )
def pantallaPersonajes():
    print("Pantalla de personajes abierta")
    canvas.delete('all')
    canvas.create_image(0,0,image=FondoImage, anchor="nw")
    canvas.image = FondoImage
    canvas.create_text(
        anchopantalla//2,
        120,
        text="Escoge a tus aliadas",
        fill ="#2821ee",
        font=("Harrington", 50, "bold")
    )
    botones=[]
    columnas=4 #Lo que hago es crear la alineacion visual en la pantalla de los 15
    for i,(nombre, imagen) in enumerate(otrospersonajes):
        x=250+(i%columnas)*170
        y=250+(i//columnas)*150
        boton=tk.Button(
            root,
            image=imagen,
            command=lambda n=nombre:[seleccionarPersonajes(n), CuadroStats(n)],
            relief="raised",
            borderwidth=5
        )
        boton.image = imagen
        botones.append(boton)
        canvas.create_window(x,y, window=boton)
    canvas.botones = botones

    botonBack= tk.Button(
        root,
        text="← Go Back",
        font= happyfontUwU,
        command=pantallaInicio
    )
    canvas.create_window(120,60,window=botonBack)
    canvas.botonBack=botonBack #reafirmo para que no se me pierda

BotonPersonajes.config(command=pantallaPersonajes)

####################  EMPIEZA LA PROGRAMACION DEL JUEGO Y AVANCE NIVELES###########

nivelActual=1
nivelesCompletados=[]  #RECURSIVIDAD CASO BASE

MapaFondo = Image.open("MapaAvanza.png")
MapaFondo= MapaFondo.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoMapa =ImageTk.PhotoImage(MapaFondo)
def pantallaMapa():
    print("pantalla mapa abierta")
    canvas.delete("all")
    canvas.create_image(0,0,image=FotoMapa, anchor= "nw")
    canvas.image =FotoMapa
    canvas.create_text(
        anchopantalla//2,
        80,
        text="El camino de tu lucha",
        font= ("Harrington", 40,"bold"),
        fill= "blue"
    )
    posicionesbotones =[
        (250,300),
        (500,220),
        (750,350),
        (1000,250),
        (1250,400)
    ]
    for i in range(5): #Iteracion, solo me permite pasar al otro nivel si desbloquee el previo
        nivel= i+1
        desbloqueado=(
            nivel==1 or nivel-1 in nivelesCompletados
        )
        if desbloqueado:
            boton = tk.Button(
                root,
                text=f"Nivel {nivel}",
                font=("Harrington", 14, "bold"),
                command=lambda n=nivel: iniciarBatalla(n)
            )
        else:
            boton=tk.Button(
                root,
                text="🔒",
                state="disabled"
            )
        canvas.create_window(
            posicionesbotones[i][0],
            posicionesbotones[i][1],
            window=boton,
            width=120,
            height=60
        )
    botonLeaderboard = tk.Button(
        root, 
        text="Leaderboard",
        command=mostrarleaderboard
    )
    canvas.create_window(
        anchopantalla-150,
        largopantalla-80,
        window=botonLeaderboard,
        width=150,
        height=50
    )
    print("Creando boton back")
    botonBack=tk.Button(
        root,
        text="← Go Back",
        font=happyfontUwU,
        bg="pink",
        fg="black",
        command=pantallaInicio
    )
    canvas.create_window( #Lo tuve que sacar de ia pq el boton no me salia
        200,
        100,
        window=botonBack,
        width=160,
        height=50
    )
    canvas.botonBack = botonBack

BotonInicio.config(command=pantallaMapa)

def iniciarBatalla(nivel): #estas son mis variables globales 
    global personajeDePlayer
    global personajeDeHollow
    global nivelEnJuego

    nivelEnJuego = nivel
    generarEquipoHollow()
    personajeDePlayer = equipoJugador [0]
    personajeDeHollow = equipoHollow [0]

    pantallaBatallaBosque()

FondoBatallaBosque= Image.open("Bosque.png")
FondoBatallaBosque = FondoBatallaBosque.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoBatallaBosque = ImageTk.PhotoImage(FondoBatallaBosque)

FondoBatallaAldea= Image.open("Aldea.png")
FondoBatallaAldea = FondoBatallaAldea.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoBatallaAldea = ImageTk.PhotoImage(FondoBatallaAldea)

FondoBatallaBarco= Image.open("Barco.png")
FondoBatallaBarco = FondoBatallaBarco.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoBatallaBarco = ImageTk.PhotoImage(FondoBatallaBarco)

FondoBatallaNave= Image.open("Nave.png")
FondoBatallaNave = FondoBatallaNave.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoBatallaNave = ImageTk.PhotoImage(FondoBatallaNave)

FondoBatallaCastillo= Image.open("Castillo.png")
FondoBatallaCastillo = FondoBatallaCastillo.resize((anchopantalla,largopantalla), Image.NEAREST)
FotoBatallaCastillo = ImageTk.PhotoImage(FondoBatallaCastillo)

def pantallaBatallaBosque():
    canvas.delete("all")
    if nivelEnJuego ==1:
        fondoActual = FotoBatallaBosque
    elif nivelEnJuego ==2:
        fondoActual =FotoBatallaAldea
    elif nivelEnJuego ==3:
        fondoActual = FotoBatallaBarco
    elif nivelEnJuego ==4:
        fondoActual= FotoBatallaNave
    else:
        fondoActual = FotoBatallaCastillo
    canvas.create_image(
        0,
        0,
        image=fondoActual,
        anchor="nw"
    )

    imagenJugador = imagenesPersonajes[personajeDePlayer]
    imagenHollow = imagenesPersonajes[personajeDeHollow]
    canvas.create_image(
        anchopantalla//3,
        largopantalla//2+100,
        image =imagenJugador
    )
    canvas.create_image(
        anchopantalla//1.5,
        largopantalla//2+100,
        image =imagenHollow
    )
    canvas.imagenJugador = imagenJugador
    canvas.imagenHollow = imagenHollow
    canvas.image=FotoBatallaBosque
    canvas.create_text(
        anchopantalla//2,
        80,
        text="Batalla",
        font=("Harrington",40,"bold"),
        fill="red"
    )
    canvas.create_text(
        350,
        250,
        text=personajeDePlayer,
        font=("Harrington",30,"bold"),
        fill="blue"
    )
    canvas.create_text(
        1000,
        250,
        text=personajeDeHollow,
        font=("Harrington",30,"bold"),
        fill="purple"
    )
    botonAtaque = tk.Button(
        root,
        text="ATACAR",
        font=("Harrington", 20, "bold"),
        command=turnoPlayer
    )
    canvas.create_window(
        anchopantalla//2,
        largopantalla-120,
        window=botonAtaque,
        width=200,
        height=70
    )
    actualizarHP()
    
def actualizarHP():
    canvas.delete("hp")
    datosJugador = statsOtrosPersonajes[personajeDePlayer]
    datosHollow = statsOtrosPersonajes[personajeDeHollow]

    canvas.create_text(
        350,
        320,
        text=f"HP:{datosJugador['HP']}",
        font=("Harrington", 20,"bold"),
        fill="green",
        tag="hp"
    )
    canvas.create_text(
        1000,
        320,
        text=f"HP:{datosHollow['HP']}",
        font=("Harrington", 20,"bold"),
        fill="red",
        tag="hp"
    )
    

########RECURSIVIDAD EN JUEGO OMGGGG DIOS SALVAME#####

def turnoPlayer():
    global personajeDeHollow
    datosJugador = statsOtrosPersonajes[personajeDePlayer]
    datosHollow = statsOtrosPersonajes[personajeDeHollow]

    damage = datosJugador["Ataque"] - datosHollow["Defensa"]
    if damage <=0:
        damage=1
    datosHollow["HP"]-=damage
    print(personajeDePlayer, "hizo", damage, "puntos damage")
    print("HP Hollow:", datosHollow["HP"])
    actualizarHP()
    if datosHollow["HP"]<=0:
        datosHollow["HP"]=0
        koHollow.append(personajeDeHollow)
        root.after(500, seleccionarNuevoHollow)
        return
    turnoHollow() #Esta es la recursividad de "turno de uno, turno de otro"

def turnoHollow():
    global personajeDeHollow
    datosJugador = statsOtrosPersonajes[personajeDePlayer]
    datosHollow = statsOtrosPersonajes[personajeDeHollow]

    damage = datosHollow["Ataque"] - datosJugador["Defensa"]
    if damage <=0:
        damage=1 #damage minimo que me piden
    datosJugador["HP"]-=damage
    print(personajeDeHollow, "hizo", damage, "puntos damage")
    print("HP Jugador:",datosJugador["HP"])
    actualizarHP()
    if datosJugador["HP"]<=0:
        datosJugador["HP"]=0
        koJugador.append(personajeDePlayer)
        root.after(500, seleccionarNuevoJugador)
        return
     
def seleccionarNuevoJugador():
    disponibles=[] #Recursividad
    for personaje in equipoJugador:
        if personaje not in koJugador:
            disponibles.append(personaje)
    if len(disponibles)==0: #recursividad listas
        print("DERROTA")
        pantallaMapa()
        return
    pantallaCambioJugador(disponibles)

def seleccionarNuevoHollow():
    global personajeDeHollow
    disponibles = []
    for personaje in equipoHollow:
        if personaje not in koHollow:
            disponibles.append(personaje)
    if len(disponibles)==0:
        print("VICTORIA")
        nivelesCompletados.append(nivelEnJuego)
        pantallaMapa()
        return
    personajeDeHollow = random.choice(disponibles) #aqui va lo random de biblioteca random
    statsOtrosPersonajes[personajeDeHollow]["HP"]=100
    pantallaBatallaBosque()

def pantallaCambioJugador(disponibles):
    canvas.delete("all")
    canvas.create_text(
        anchopantalla//2,
        100,
        text="Escoge otro personaje",
        font=("Harrington",40,"bold"),
        fill="white"
    )
    botones=[]
    for i, personaje in enumerate (disponibles):
        imagen = imagenesPersonajes[personaje]
        boton =tk.Button(
            root,
            image=imagen,
            command=lambda p=personaje: cambiarPersonaje(p)
        )
        botones.append(boton)
        canvas.create_window(
            400+i*250,
            largopantalla//2,
            window=boton
        )
        canvas.botones=botones

def cambiarPersonaje(personaje):
    global personajeDePlayer
    personajeDePlayer = personaje
    statsOtrosPersonajes[personaje]["HP"]=100
    pantallaBatallaBosque()
########RECURSIVIDAD EN JUEGO OMGGGG DIOS SALVAME#####
print("Boton back creado")
generarEquipoHollow()
root.mainloop()

