import tkinter as tk
import calendar
from datetime import datetime

class CalendarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calendario")
        self.root.geometry("420x480")
        self.root.resizable(False, False)

        # COLORES PERSONALIZADOS
        self.color_fondo = "#F4F6F9"
        self.color_header = "#2C3E50"
        self.color_boton = "#3498DB"
        self.color_hoy = "#E74C3C"
        self.color_seleccion = "#2ECC71"
        self.color_texto = "#2C3E50"

        self.meses_es = [
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ]

        self.root.configure(bg=self.color_fondo)

        self.año = datetime.now().year
        self.mes = datetime.now().month
        self.hoy = datetime.now()
        self.dia_seleccionado = None

        self.crear_header()
        self.crear_calendario()

    def crear_header(self):
        header = tk.Frame(self.root, bg=self.color_fondo)
        header.pack(pady=20)

        tk.Button(
            header, text="◀",
            bg=self.color_boton, fg="white",
            bd=0, width=3,
            command=self.mes_anterior
        ).grid(row=0, column=0, padx=10)

        self.label_mes = tk.Label(
            header,
            font=("Segoe UI", 16, "bold"),
            bg=self.color_fondo,
            fg=self.color_header
        )
        self.label_mes.grid(row=0, column=1, padx=10)

        tk.Button(
            header, text="▶",
            bg=self.color_boton, fg="white",
            bd=0, width=3,
            command=self.mes_siguiente
        ).grid(row=0, column=2, padx=10)

    def crear_calendario(self):
        self.frame_cal = tk.Frame(self.root, bg=self.color_fondo)
        self.frame_cal.pack()

        self.label_fecha = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 11),
            bg=self.color_fondo,
            fg=self.color_header
        )
        self.label_fecha.pack(pady=10)

        self.actualizar_calendario()

    def actualizar_calendario(self):
        for widget in self.frame_cal.winfo_children():
            widget.destroy()

        self.label_mes.config(text=f"{self.meses_es[self.mes - 1]} {self.año}")

        dias_semana = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

        # Encabezado días
        for col, dia in enumerate(dias_semana):
            tk.Label(
                self.frame_cal,
                text=dia,
                font=("Segoe UI", 10, "bold"),
                bg=self.color_fondo,
                fg=self.color_header
            ).grid(row=0, column=col, padx=8, pady=8)

        cal = calendar.Calendar(firstweekday=0)
        mes_dias = cal.monthdayscalendar(self.año, self.mes)

        for fila, semana in enumerate(mes_dias):
            for col, dia in enumerate(semana):
                if dia != 0:

                    # 🎯 Día actual
                    if (dia == self.hoy.day and
                        self.mes == self.hoy.month and
                        self.año == self.hoy.year):

                        color = self.color_hoy
                        texto = "white"

                    # ✅ Día seleccionado
                    elif dia == self.dia_seleccionado:
                        color = self.color_seleccion
                        texto = "white"

                    else:
                        color = "white"
                        texto = self.color_texto

                    tk.Button(
                        self.frame_cal,
                        text=str(dia),
                        font=("Segoe UI", 10),
                        bg=color,
                        fg=texto,
                        width=4,
                        height=2,
                        bd=0,
                        command=lambda d=dia: self.seleccionar_dia(d)
                    ).grid(row=fila+1, column=col, padx=5, pady=5)

    def seleccionar_dia(self, dia):
        self.dia_seleccionado = dia
        fecha = datetime(self.año, self.mes, dia)
        
        # Listas en español
        dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio",
             "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
        dia_semana = dias[fecha.weekday()]
        nombre_mes = meses[self.mes - 1]

        # Formato solicitado
        texto_formateado = f"{dia_semana}, {dia} {nombre_mes} {self.año}"

        self.label_fecha.config(text=texto_formateado)


        self.actualizar_calendario()

    def mes_anterior(self):
        self.mes -= 1
        if self.mes < 1:
            self.mes = 12
            self.año -= 1
        self.dia_seleccionado = None
        self.actualizar_calendario()

    def mes_siguiente(self):
        self.mes += 1
        if self.mes > 12:
            self.mes = 1
            self.año += 1
        self.dia_seleccionado = None
        self.actualizar_calendario()


if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarioApp(root)
    root.mainloop()