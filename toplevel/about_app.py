from customtkinter import CTkToplevel, CTkLabel, YES

class AboutApp(CTkToplevel):
  def __init__(self, master):
    super().__init__(master)

    self.title("A propos de Verba")

    screen_width = self.winfo_screenwidth()
    screen_height = self.winfo_screenheight()
    window_width = max(360, min(620, int(screen_width * 0.45)))
    window_height = max(240, min(360, int(screen_height * 0.35)))
    position_x = (screen_width - window_width) // 2
    position_y = (screen_height - window_height) // 2

    self.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
    self.minsize(360, 240)

    # Titre
    self.title_label = CTkLabel(
      self,
      text="Verba est une application gratuite et open source développée par \"Programmeur Community\" dans le but de permettre à tous d'apprendre à conjuguer des verbes.",
      font=("Poppins", 12),
      wraplength=window_width - 80,
      justify="center"
    )
    self.title_label.pack(padx=40, pady=40, fill="both", expand=YES)

    self.bind("<Configure>", self._adapt_text)

  def _adapt_text(self, event):
    if event.widget is self:
      self.title_label.configure(wraplength=max(200, event.width - 80))
