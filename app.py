import tkinter as tk
import webbrowser
from customtkinter import CTk, set_appearance_mode, set_default_color_theme
from search_frame import SearchFrame
from display_frame import DisplayFrame
from toplevel.about_app import AboutApp

class App(CTk):
  def __init__(self):
    super().__init__()
    set_appearance_mode("system")
    set_default_color_theme("themes/custom-theme.json")

    self.title("Verba")
    self.geometry("1280x720")
    self.minsize(960, 580)

    self.create_menu_bar()

    self.display_frame = DisplayFrame(self, fg_color="transparent")
    self.search_frame = SearchFrame(self, self.display_frame)

    self.search_frame.grid(row=0, column=0, padx=(0, 3), sticky="nsw")
    self.display_frame.grid(row=0, column=1, padx=(3, 0), sticky="nsew")

    self.grid_rowconfigure(0, weight=1)
    self.grid_columnconfigure(0, weight=1)
    self.grid_columnconfigure(1, weight=6)

  def create_menu_bar(self):
    menu_bar = tk.Menu()

    # Menu fichier
    file_menu = tk.Menu(menu_bar, tearoff=0)
    file_menu.add_command(label="Nouveau", command=self.new_document)
    file_menu.add_separator()
    file_menu.add_command(label="Quitter", command=self.quit)
    menu_bar.add_cascade(label="Fichier", menu=file_menu)

    # Menu A propos
    about_menu = tk.Menu(menu_bar, tearoff=0)
    about_menu.add_command(label="Code source", command=self.open_source_code)
    about_menu.add_command(label="A propos de Verba", command=self.show_about_app_toplevel)
    menu_bar.add_cascade(label="A propos", menu=about_menu)

    self.config(menu=menu_bar)

  def open_source_code(self):
    webbrowser.open("https://github.com/Programmeur-Community/Verba")

  def new_document(self):
    self.search_frame.input_verb.delete(0, tk.END)

    for tab in (
      self.display_frame.indicative_tab,
      self.display_frame.subjonctive_tab,
      self.display_frame.conditional_tab,
      self.display_frame.imperative_tab,
      self.display_frame.participle_tab
    ):
      tab.verb = ""
      tab.clean_widgets()

    self.display_frame.moods_tabview.set("Indicatif")
    self.search_frame.input_verb.focus_set()

  def show_about_app_toplevel(self):
    AboutApp(self)


app = App()
app.mainloop()
