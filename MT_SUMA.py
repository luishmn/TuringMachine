import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
import time

estado = "q1"

transitions = {'q1 00B': "q1 000 L",
               'q1 01B': "q1 011 L", 
               'q1 10B': "q1 101 L",  
               'q1 BBB': "q3 BBB R",
               'q1 11B': "q2 110 L",
               'q2 00B': "q1 001 L",
               'q2 01B': "q2 010 L",
               'q2 10B': "q2 100 L",
               'q2 11B': "q2 111 L",
               'q2 BBB': "q3 BB1 R",
               }

# Función para limpiar la máquina
def reload():
    entries = [ ent_A1, ent_A2, ent_A3, ent_A4, ent_A5, ent_A6, ent_A7, ent_A8, ent_A9, ent_A10,ent_B1, ent_B2, ent_B3, ent_B4, ent_B5, ent_B6, ent_B7, ent_B8, ent_B9, ent_B10,ent_C1,    ent_C2, ent_C3, ent_C4, ent_C5, ent_C6, ent_C7, ent_C8, ent_C9, ent_C10
    ]
    global vcmd2, estado

    for entry in entries:
        entry.delete(0, tk.END)
        entry.config(validate='key', validatecommand=vcmd2)
    btnStart.config(state="disabled", bg="#A72323", text="OFF")
    btnInsert.config(state="normal")
    estado = "q1"
    label_estado.config(text=estado)
    label_imagen.place(x=1225,y=580)
    label_estado.place(x=1225,y=645)
    

def inserta():
    estado = "q1"
    label_estado.config(text=estado)
    label_imagen.place(x=1225,y=580)
    label_estado.place(x=1225,y=645)
    
    n1 = ent_LN1.get()
    n2 = ent_LN2.get()
    if n1 == "" or n2 == "":
        messagebox.showerror("ERROR","No se admiten campos vacíos\nasegúrese de escribir los dos números")
    else:
        if len(n1) != 9:
            while len(n1) != 9:
                n1 = "0" + n1
        #print("Nnum 1: ",n1)        
        
        if len(n2) != 9:
            while len(n2) != 9:
                n2 = "0" + n2
        #print("Nnum 2: ",n2)
        global entriesA, entriesB, entriesC
        #Rellena el primer número en la fila 1
        for ent in range(1,10):
            valor = tk.StringVar(value = n1[0])
            entriesA[ent].config(textvariable = valor)
            n1 = n1[1:]
        #Rellena el segundo número en la fila 2
        for ent in range(1,10):
            valor = tk.StringVar(value = n2[0])
            entriesB[ent].config(textvariable = valor)
            n2 = n2[1:]
        #Rellena las 'B' en la primera columna y ultima fila
        entriesA[0].config(textvariable = tk.StringVar(value = "B"))
        entriesB[0].config(textvariable = tk.StringVar(value = "B"))
        for ent in entriesC:
            ent.config(textvariable = tk.StringVar(value = "B"))
        btnStart.config(state="normal")
            
                    
#Función para limitar las casillas para ingresar los numeros a solo poner 9 caracteres que solo sean 0 o 1
def valida_input(char, current_text):
    # Limitar la longitud a 1 caracter
    if len(current_text) > 9:
        return False
    # Permitir solo números 0 o 1
    if char not in "01":
        return False
    return True

#Función para limitar a cero caracteres las casillas y no poder escribir 
def valida_input2(char, current_text):
    if len(current_text) > 0:
        return False
    if char not in "":
        return False
    return True

def bloquear(entrada):
    entrada.config(state="readonly")

def bloquear(entrada):
    entrada.config(state="normal")


def suma():
    btnStart.config(state="normal", bg="#73B238", text="ON")
    pos = 9
    resu = False
    while resu == False:
        global entriesA, entriesB, entriesC, estado, transitions 
        combinacion = ""
        combinacion += estado + " "
        combinacion = combinacion + entriesA[pos].get()
        combinacion += entriesB[pos].get()
        combinacion += entriesC[pos].get()
        
        print("Combinacion ",combinacion)
        
        if not estado == "q3": 
            entriesA[pos].config(foreground="white")
            root.update()
            time.sleep(0.5)
            entriesB[pos].config(foreground="white")
            root.update()
            time.sleep(0.5)
            entriesC[pos].config(foreground="white")
            root.update()
            time.sleep(0.5)
        
        if combinacion in transitions:
            tran = transitions[combinacion]
            print("Transicion ",tran)
            print("Nuevo estado ",tran[0:2])
            print(f"Salida '{tran[3:6]}'")
            print("Direccion ",tran[7],"\n")
            estado = tran[0:2]
            salida = tran[3:6]
            direccion = tran[7]
            
            entriesA[pos].config(textvariable=tk.StringVar(value=salida[0]))
            root.update()
            time.sleep(0.5)
            entriesB[pos].config(textvariable=tk.StringVar(value=salida[1]))
            root.update()
            time.sleep(0.5)
            entriesC[pos].config(textvariable=tk.StringVar(value=salida[2]))
            root.update()
            time.sleep(0.5)
            
            entriesA[pos].config(foreground="#FC4850")
            root.update()
            time.sleep(0.5)
            entriesB[pos].config(foreground="#FC4850")
            root.update()
            time.sleep(0.5)
            entriesC[pos].config(foreground="#FC4850")
            root.update()
            time.sleep(0.5)
            
            
            posLbl1 = label_imagen.place_info()
            posLbl1X = int(posLbl1['x'])
            posLbl2 = label_estado.place_info()
            posLbl2X = int(posLbl2['x'])
            
            if direccion == "L":
                pos -= 1
                label_estado.config(text=estado)
                root.update()
                label_imagen.place(x=posLbl1X - 128)
                label_estado.place(x=posLbl2X - 128)
                root.update()
                time.sleep(0.5)
            elif direccion == "R":
                pos += 1
                label_estado.config(text=estado)
                root.update()
                label_imagen.place(x=posLbl1X + 128)
                label_estado.place(x=posLbl2X + 128)
                root.update()
                time.sleep(0.5)   
            
            if estado == "q3":
                res = ""
                for ent in entriesC:
                    res += ent.get()
                btnStart.config(state="disabled", bg="#A72323", text="OFF")
                root.update()
                print("Resultado: ",res)
                print("Pos ",pos)
                resu = False
                btnInsert.config(state="disabled")
                messagebox.showinfo("EXITO", f"La suma se ha completado correctamente\nEl resultado es {res}")

        else:
            #messagebox.showerror("ERROR", "Ha ocurrido un error al realizar la suma")    
            resu = True
   



root = tk.Tk()
root.geometry("1446x821+40+30")
root.config(bg="#3F3E3E")
root.resizable(width=False,height=False)
root.title("TURING MACHINE - TEAM FOCUS")


vcmd = (root.register(valida_input), '%S', '%P')
vcmd2 = (root.register(valida_input2), '%S', '%P')

casB = tk.StringVar(value="B")
cas1 = tk.StringVar(value="1")
cas0 = tk.StringVar(value="0")
casNone = tk.StringVar(value="")

ent_A1 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A1.place(x=90,y=262)
ent_A2 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A2 .place(x=210,y=262)
ent_A3 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A3.place(x=330,y=262)
ent_A4 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A4.place(x=450,y=262)
ent_A5 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A5.place(x=570,y=262)
ent_A6 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A6.place(x=690,y=262)
ent_A7 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A7.place(x=810,y=262)
ent_A8 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A8.place(x=930,y=262)
ent_A9 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A9.place(x=1050,y=262)
ent_A10 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_A10.place(x=1170,y=262)

ent_B1 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B1.place(x=90,y=362)
ent_B2 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B2.place(x=210,y=362)
ent_B3 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B3.place(x=330,y=362)
ent_B4 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B4.place(x=450,y=362)
ent_B5 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B5.place(x=570,y=362)
ent_B6 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B6.place(x=690,y=362)
ent_B7 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B7.place(x=810,y=362)
ent_B8 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B8.place(x=930,y=362)
ent_B9 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B9.place(x=1050,y=362)
ent_B10 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_B10.place(x=1170,y=362)

ent_C1 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C1.place(x=90,y=462)
ent_C2 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C2.place(x=210,y=462)
ent_C3 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C3.place(x=330,y=462)
ent_C4 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C4.place(x=450,y=462)
ent_C5 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C5.place(x=570,y=462)
ent_C6 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C6.place(x=690,y=462)
ent_C7 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C7.place(x=810,y=462)
ent_C8 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C8.place(x=930,y=462)
ent_C9 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C9.place(x=1050,y=462)
ent_C10 = tk.Entry(root,foreground="#FC4850",bg="#1F1F1F",font=("JMH Typewriter",45),width=3,justify="center",bd=0,validate="key",validatecommand=vcmd2)
ent_C10.place(x=1170,y=462)


btnInsert = tk.Button(root,command=inserta,text="Insert", font=("JMH Typewriter",15),bg="#75756F",bd=0,width=10,foreground="white")
btnInsert.place(x=877,y=68)
btnReload = tk.Button(root,command=reload,text="Reload", font=("JMH Typewriter",15),bg="#75756F",bd=0,width=10,foreground="white")
btnReload.place(x=1017,y=68)
btnStart = tk.Button(root,command=suma,text="OFF", font=("JMH Typewriter",15),bg="#A72323",bd=0,width=10,foreground="white", state="disabled")
btnStart.place(x=1242,y=68)


lbl_N1 = tk.Label(root,bg="#3F3E3E",text="Number 1",font=("JMH Typewriter",15),foreground="white").place(x=90,y=60)
lbl_N2 = tk.Label(root,bg="#3F3E3E",text="Number 2",font=("JMH Typewriter",15),foreground="white").place(x=280,y=60)

ent_LN1 = tk.Entry(root,font=("JMH Typewriter",15),width=15,validate="key",validatecommand=vcmd)
ent_LN1.place(x=90,y=93)
ent_LN2 = tk.Entry(root,font=("JMH Typewriter",15),width=15,validate="key",validatecommand=vcmd)
ent_LN2.place(x=280,y=93)

imagen_original = Image.open("img/flecha.png")
imagen_original.thumbnail((50,50 ), Image.ADAPTIVE)
imagen_tk = ImageTk.PhotoImage(imagen_original)
label_imagen = tk.Label(root, image=imagen_tk)
label_imagen.config(bg="#3F3E3E")

label_imagen.place(x=1225,y=580)

label_estado = tk.Label(root,bg="#3F3E3E",text=estado,font=("JMH Typewriter",35),foreground="white")
label_estado.place(x=1225,y=645)

entriesA = [ ent_A1, ent_A2, ent_A3, ent_A4, ent_A5, ent_A6, ent_A7, ent_A8, ent_A9, ent_A10]
entriesB = [ent_B1, ent_B2, ent_B3, ent_B4, ent_B5, ent_B6, ent_B7, ent_B8, ent_B9, ent_B10]
entriesC = [ent_C1, ent_C2, ent_C3, ent_C4, ent_C5, ent_C6, ent_C7, ent_C8, ent_C9, ent_C10]

root.mainloop()

