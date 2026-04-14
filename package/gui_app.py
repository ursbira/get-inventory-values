# gui_app do projeto omni_clean_report_urs
# Criar a janela do aplicativo
import customtkinter
import customtkinter as ctk
import logging
from PIL import Image
from pathlib import Path
from .gui_components import MyCheckboxFrame, MyRadiobuttonFrame
from .gui_components import MyHeaderFrame, TextHandler


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__(fg_color='#ffffff')

        self.title("my app")
        self.geometry("700x700")
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=0)

        ctk.set_appearance_mode("Light")
        ctk.set_default_color_theme("blue")

        root_path = Path(__file__).parent.parent
        icon_window_path = root_path / "favicon.ico"
        logo_header_path = root_path / "favicon.ico"

        # Configuração do Ícone da Janela/Barra de Tarefas
        if icon_window_path.exists():
            try:
                # O after(200, ...) ajuda o Windows 11 a processar a alteração do ícone após a janela abrir
                self.after(200, lambda: self.iconbitmap(str(icon_window_path)))
            except Exception as e:
                print(f"Erro ao carregar o ícone da barra: {e}")

        icone_logo = None
        if logo_header_path.exists():
            try:
                img = Image.open(logo_header_path)
                icone_logo = ctk.CTkImage(light_image=img, dark_image=img, size=(40, 40))
            except FileNotFoundError:
                print(f"Aviso: Ícone '{logo_path}' não encontrado. A logo não será exibida.")

        self.heder_frame_1 = MyHeaderFrame(self, "Conversor de Arquivos para DRG 2.0", image=icone_logo)
        self.heder_frame_1.grid(row=0, column=0, columnspan=3, padx=0, pady=(0, 0), sticky="ew")

        self.checkbox_frame_1 = MyCheckboxFrame(self, "Values", values=["value 1", "value 2", "value 3"])
        self.checkbox_frame_1.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="nsew")

        self.checkbox_frame_2 = MyCheckboxFrame(self, "Options", values=["option 1", "option 2"])
        # self.checkbox_frame_2.configure(fg_color="transparent")
        self.checkbox_frame_2.grid(row=1, column=1, padx=(0, 10), pady=(10, 0), sticky="nsew")

        self.radiobutton_frame = MyRadiobuttonFrame(self, "Options", values=["option 1", "option 2"])
        self.radiobutton_frame.grid(row=1, column=2, padx=(0, 10), pady=(10, 0), sticky="nsew")

        self.button = customtkinter.CTkButton(self, text="my button", command=self.button_callback, fg_color=("#DB3E39", "#821D1A"))
        self.button.grid(row=3, column=0, padx=10, pady=10, sticky="ews", columnspan=3)

        # Configuração do Log
        # self.grid_rowconfigure(2, weight=1)  # Faz a linha do log expandir

        # 1. Criação do Widget de Log (Linha 2, ocupando 3 colunas)
        self.textbox_log = ctk.CTkTextbox(self,
                                          height=150,
                                          state="disabled",
                                          font=("Consolas", 12),
                                          fg_color="#F2F2F2",
                                          text_color="#000000",
                                          border_color="#CCCCCC",
                                          border_width=1
                                          )
        self.textbox_log.grid(row=2, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

        # 2. Conectar o Logger da aplicação ao Textbox
        self.logger = logging.getLogger()  # Pega o logger raiz
        self.text_handler = TextHandler(self.textbox_log)

        # Define o mesmo formato que você já usa no transform.py
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', '%H:%M:%S')
        self.text_handler.setFormatter(formatter)

        self.logger.addHandler(self.text_handler)

        self.logger.info("Sistema OmniCleanReport URS iniciado com sucesso.")

    def button_callback(self):
        print("checkbox_frame_1:", self.checkbox_frame_1.get())
        print("checkbox_frame_2:", self.checkbox_frame_2.get())
        print("radiobutton_frame:", self.radiobutton_frame.get())
