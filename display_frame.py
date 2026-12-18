from tab.base_tab_view import BaseTabView
from customtkinter import CTkScrollableFrame, CTkTabview

class DisplayFrame(CTkScrollableFrame):
  """
    Classe pour afficher la vue regroupant toutes les Tabs.
  """
  def __init__(self, master, **kwargs):
    super().__init__(master, **kwargs)
    # Création de la Tab
    self.moods_tabview = CTkTabview(
      self, anchor="center", fg_color="transparent",
      text_color=("black", "white"), text_color_disabled="#343638",
      segmented_button_fg_color=("#F9F9FA", "#343638"),
      segmented_button_selected_color=("gray90", "gray"),
      segmented_button_unselected_color=("white", "#343638"),
      segmented_button_selected_hover_color=("gray90", "gray")
    )
    self.moods_tabview.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

    # Ajout des Tab
    for mood_label in ["Indicatif", "Subjonctif", "Conditionnel", "Impératif", "Participe"]:
      self.moods_tabview.add(mood_label)

    # On construit les vues des Tabs
    self.indicative_tab = BaseTabView(
      self.moods_tabview.tab("Indicatif"),
      "indicatif",
      [
        "présent",
        "imparfait",
        "passé-simple",
        "futur-simple",
        "passé-composé",
        "plus-que-parfait",
        "passé-antérieur",
        "futur-antérieur"
      ]
    )
    self.subjonctive_tab = BaseTabView(
      self.moods_tabview.tab("Subjonctif"),
      "subjonctif",
      [
        "présent",
        "imparfait",
        "passé",
        "plus-que-parfait"
      ]
    )
    self.conditional_tab = BaseTabView(
      self.moods_tabview.tab("Conditionnel"),
      "conditionnel",
      [
        "présent",
        "passé"
      ]
    )
    self.imperative_tab = BaseTabView(
      self.moods_tabview.tab("Impératif"),
      "imperatif",
      [
        "imperatif-présent",
        "imperatif-passé"
      ]
    )
    self.participle_tab = BaseTabView(
      self.moods_tabview.tab("Participe"),
      "participe",
      [
        "participe-présent",
        "participe-passé"
      ]
    )

    # Configuration de lignes et colonnes
    self.grid_rowconfigure(0, weight=1)
    self.grid_columnconfigure(0, weight=1)

  def get_verb_to_conjugate(self, verb: str):
    """
      Cette méthode envoie le verbe à chaque Tab pour la conjugaison
    """
    self.indicative_tab.get_verb(verb)
    self.subjonctive_tab.get_verb(verb)
    self.conditional_tab.get_verb(verb)
    self.imperative_tab.get_verb(verb)
    self.participle_tab.get_verb(verb)
