from customtkinter import CTkFrame, CTkLabel, CTkTextbox
from verbecc.conjugator import Conjugator
from tkinter import messagebox

class BaseTabView:
  def __init__(self, tab_frame: CTkFrame, mood: str, tenses: list[str]):
    self.tab_frame = tab_frame
    self.mood = mood
    self.tenses_list = tenses
    self.verb = ""
    self.conjugator = Conjugator("fr")

    self.tab_frame.grid_rowconfigure(1, weight=1)
    for i in range(3):
      self.tab_frame.grid_columnconfigure(i, weight=1)

  def get_verb(self, verb: str):
    self.verb = verb.strip()
    self.conjugate_verb()

  def clean_widgets(self):
    for widget in self.tab_frame.winfo_children():
      widget.destroy()

  def conjugate_verb(self):
    if not self.verb and not self.mood:
      return

    self.clean_widgets()
    
    try:
      conjugation = self.conjugator.conjugate(self.verb)
      conj = conjugation["moods"]

      if self.mood not in conj:
        return

      conj_mood = conj[self.mood]
      row = 0
      col = 0

      for tense in self.tenses_list:
        if tense not in conj_mood:
          continue
        
        conj_tense = conj_mood[tense]
        text_display = "\n".join(conj_tense) + "\n"

        # Afficher les text_box
        box = CTkFrame(self.tab_frame, fg_color="transparent")
        label = CTkLabel(box, text=tense.capitalize(), font=("Poppins", 14))
        text_box = CTkTextbox(box, font=("Consolas", 20), width=250, height=190)
        text_box.insert("0.0", text_display)
        text_box.configure(state="disabled")
  
        label.grid(row=0, column=0, pady=(0, 10))
        text_box.grid(row=1, column=0)
        box.grid(row=row, column=col, padx=10, pady=(30, 0), sticky="nsew")

        col += 1
        if col == 3:
          col = 0
          row += 1

    except Exception as e:
      messagebox.showwarning(
        "Attention à l'orthographe",
        f"Une erreur s'est produite lors de la conjugaison du verbe \"{self.verb}\". Assurez-vous qu'il est bien orthographié."
      )
