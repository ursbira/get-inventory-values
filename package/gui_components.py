# gui_app do projeto omni_clean_report_urs
# Criar os componentes da janela e o TextHandler para mostrar os logs na janela
import customtkinter
customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")
import logging
from typing import Any


class TextHandler(logging.Handler):
    """
    Handler de log customizado para o CustomTkinter.
    
    Direciona mensagens de log para um widget CTkTextbox de forma 
    segura (thread-safe), garantindo que a interface não trave 
    durante o processamento dos dados NBS.
    """

    def __init__(self, textbox: Any) -> None:
        """
        Inicializa o handler vinculando-o a um widget de texto.

        Args:
            textbox (customtkinter.CTkTextbox): O widget onde as 
                                                mensagens serão exibidas.
        """
        super().__init__()
        self.textbox: Any = textbox

    def emit(self, record: logging.LogRecord) -> None:
        """
        Formata e envia a mensagem para o widget via agendamento after().
        """
        msg: str = self.format(record)
        # O tkinter exige o uso de after() para atualizações de thread-safe na UI
        # O after(0, ...) coloca a tarefa na fila principal da interface
        self.textbox.after(0, self._append_text, msg)

    def _append_text(self, msg: str) -> None:
        """
        Realiza a inserção física do texto no widget.
        """
        self.textbox.configure(state="normal")
        self.textbox.insert("end", f"{msg}\n")
        self.textbox.see("end")
        self.textbox.configure(state="disabled")


class MyHeaderFrame(customtkinter.CTkFrame):
    def __init__(self, master, title, image=None):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)

        if image:
            self.label_titulo = customtkinter.CTkLabel(
                self,
                text=f"   {title}",
                image=image,
                compound="left",
                font=customtkinter.CTkFont(size=20, weight="bold")
            )
        else:
            self.label_titulo = customtkinter.CTkLabel(
                self,
                text=title,
                font=customtkinter.CTkFont(size=20, weight="bold")
            )

        self.label_titulo.grid(row=0, column=0, padx=10, pady=5)


class MyRadiobuttonFrame(customtkinter.CTkFrame):
    def __init__(self, master, title, values):
        super().__init__(master, fg_color="#F2F2F2", border_color="#D2D2D2", border_width=1)
        self.grid_columnconfigure(0, weight=1)
        self.values = values
        self.title = title
        self.radiobuttons = []
        self.variable = customtkinter.StringVar(value="")

        self.title = customtkinter.CTkLabel(
            self,
            text=self.title,
            fg_color="#003867",
            text_color="#FBFBFB",
            corner_radius=6,
            font=customtkinter.CTkFont(
                family="Segoe UI", size=13, weight="bold")
            )
        self.title.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            radiobutton = customtkinter.CTkRadioButton(self, text=value, value=value, radiobutton_width=16, radiobutton_height=16, variable=self.variable)
            radiobutton.grid(row=i + 1, column=0, padx=10, pady=(10, 0), sticky="w")
            self.radiobuttons.append(radiobutton)

    def get(self):
        return self.variable.get()

    def set(self, value):
        self.variable.set(value)


class MyCheckboxFrame(customtkinter.CTkFrame):
    def __init__(self, master, title, values):
        super().__init__(master, fg_color="#F2F2F2", border_color="#D2D2D2", border_width=1)
        self.grid_columnconfigure(0, weight=1)
        self.values = values
        self.title = title
        self.checkboxes = []

        self.title = customtkinter.CTkLabel(
            self,
            text=self.title,
            fg_color="#003867",
            text_color="#FBFBFB",
            corner_radius=6,
            font=customtkinter.CTkFont(
                family="Segoe UI", size=13, weight="bold")
            )
        self.title.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            checkbox = customtkinter.CTkCheckBox(self, text=value, checkbox_width=16, checkbox_height=18, text_color="#003867", fg_color="#003867", hover_color="#D2D2D2")
            checkbox.grid(row=i+1, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        checked_checkboxes = []
        for checkbox in self.checkboxes:
            if checkbox.get() == 1:
                checked_checkboxes.append(checkbox.cget("text"))
        return checked_checkboxes
