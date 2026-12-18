from customtkinter import CTkFrame, CTkLabel, CTkButton, CTkEntry

class SearchFrame(CTkFrame):
  """
    Classe pour afficher la vue contenant principalement une barre de recherche et un bouton d'action.
  """
  def __init__(self, master, display_frame, **kwargs):
    super().__init__(master, **kwargs)
    # On récupère la display_frame pour lui envoyer le verbe à conjuguer
    self.display_frame = display_frame

    self.input_verb_lbl = CTkLabel(self, text="Saisir un verbe", font=("Poppins", 28, "bold"))
    self.input_verb = CTkEntry(self, placeholder_text="Ex : manger", font=("Poppins", 14))
    self.input_verb.bind("<Return>", lambda event: self.handle_conjugate())
    self.btn = CTkButton(
      self, text="Conjuguer", font=("Poppins", 14),
      command=self.handle_conjugate
    )

    self.input_verb_lbl.grid(row=0, column=0, padx=20, pady=(20, 0), sticky="w")
    self.input_verb.grid(row=1, column=0, padx=20, pady=(8, 0), sticky="ew")
    self.btn.grid(row=2, column=0, padx=20, pady=(15, 0), sticky="new")

    # Configuration de lignes et colonnes
    self.grid_rowconfigure(3, weight=1)
    self.grid_columnconfigure(0, weight=1)

  def handle_conjugate(self):
    verb = self.input_verb.get()
    if verb and self.display_frame is not None:
      # Transmettre le verbe aux Tabs pour l'affichage
      self.display_frame.get_verb_to_conjugate(verb)
