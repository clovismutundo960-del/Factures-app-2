import json
import os
from datetime import date, datetime

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


def chemin_fichier(app):
    return os.path.join(app.user_data_dir, "factures.json")


def charger(app):
    chemin = chemin_fichier(app)
    if os.path.exists(chemin):
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    return []


def sauver(app, factures):
    with open(chemin_fichier(app), "w", encoding="utf-8") as f:
        json.dump(factures, f, ensure_ascii=False, indent=2)


def message_relance(f):
    echeance = datetime.strptime(f["echeance"], "%Y-%m-%d").date()
    jours = (date.today() - echeance).days
    return (
        f"Bonjour {f['client']}, sauf erreur de ma part, la facture de "
        f"{f['montant']} euros échue le {f['echeance']} n'a pas encore été "
        f"réglée ({jours} jours de retard). Pouvez-vous me confirmer la date "
        f"de paiement ? Cordialement."
    )


class Ecran(BoxLayout):
    def __init__(self, app, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=8, **kwargs)
        self.app = app
        self.factures = charger(app)

        self.client = TextInput(hint_text="Nom du client", multiline=False,
                                size_hint_y=None, height=100)
        self.montant = TextInput(hint_text="Montant en euros", multiline=False,
                                 input_filter="float", size_hint_y=None, height=100)
        self.echeance = TextInput(hint_text="Date d'échéance AAAA-MM-JJ",
                                  multiline=False, size_hint_y=None, height=100)
        bouton_ajout = Button(text="Ajouter la facture", size_hint_y=None, height=120)
        bouton_ajout.bind(on_press=self.ajouter)
        bouton_relance = Button(text="Voir les relances", size_hint_y=None, height=120)
        bouton_relance.bind(on_press=self.afficher_relances)

        self.sortie = Label(text="", size_hint_y=None, halign="left", valign="top")
        self.sortie.bind(width=lambda *a: setattr(
            self.sortie, "text_size", (self.sortie.width, None)))
        self.sortie.bind(texture_size=lambda *a: setattr(
            self.sortie, "height", self.sortie.texture_size[1]))
        defilement = ScrollView()
        defilement.add_widget(self.sortie)

        for w in (self.client, self.montant, self.echeance,
                  bouton_ajout, bouton_relance, defilement):
            self.add_widget(w)

    def ajouter(self, *args):
        try:
            datetime.strptime(self.echeance.text.strip(), "%Y-%m-%d")
            montant = float(self.montant.text.replace(",", "."))
        except ValueError:
            self.sortie.text = "Montant ou date invalide. Format de date : AAAA-MM-JJ."
            return
        self.factures.append({
            "client": self.client.text.strip(),
            "montant": montant,
            "echeance": self.echeance.text.strip(),
            "payee": False,
        })
        sauver(self.app, self.factures)
        self.client.text = self.montant.text = self.echeance.text = ""
        self.sortie.text = "Facture ajoutée."

    def afficher_relances(self, *args):
        retard = [
            f for f in self.factures
            if not f["payee"]
            and datetime.strptime(f["echeance"], "%Y-%m-%d").date() < date.today()
        ]
        if not retard:
            self.sortie.text = "Aucune facture en retard."
        else:
            self.sortie.text = "\n\n".join(message_relance(f) for f in retard)


class FacturesApp(App):
    def build(self):
        return Ecran(self)


if __name__ == "__main__":
    FacturesApp().run()import json
import os
from datetime import date, datetime

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


def chemin_fichier(app):
    return os.path.join(app.user_data_dir, "factures.json")


def charger(app):
    chemin = chemin_fichier(app)
    if os.path.exists(chemin):
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    return []


def sauver(app, factures):
    with open(chemin_fichier(app), "w", encoding="utf-8") as f:
        json.dump(factures, f, ensure_ascii=False, indent=2)


def message_relance(f):
    echeance = datetime.strptime(f["echeance"], "%Y-%m-%d").date()
    jours = (date.today() - echeance).days
    return (
        f"Bonjour {f['client']}, sauf erreur de ma part, la facture de "
        f"{f['montant']} euros échue le {f['echeance']} n'a pas encore été "
        f"réglée ({jours} jours de retard). Pouvez-vous me confirmer la date "
        f"de paiement ? Cordialement."
    )


class Ecran(BoxLayout):
    def __init__(self, app, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=8, **kwargs)
        self.app = app
        self.factures = charger(app)

        self.client = TextInput(hint_text="Nom du client", multiline=False,
                                size_hint_y=None, height=100)
        self.montant = TextInput(hint_text="Montant en euros", multiline=False,
                                 input_filter="float", size_hint_y=None, height=100)
        self.echeance = TextInput(hint_text="Date d'échéance AAAA-MM-JJ",
                                  multiline=False, size_hint_y=None, height=100)
        bouton_ajout = Button(text="Ajouter la facture", size_hint_y=None, height=120)
        bouton_ajout.bind(on_press=self.ajouter)
        bouton_relance = Button(text="Voir les relances", size_hint_y=None, height=120)
        bouton_relance.bind(on_press=self.afficher_relances)

        self.sortie = Label(text="", size_hint_y=None, halign="left", valign="top")
        self.sortie.bind(width=lambda *a: setattr(
            self.sortie, "text_size", (self.sortie.width, None)))
        self.sortie.bind(texture_size=lambda *a: setattr(
            self.sortie, "height", self.sortie.texture_size[1]))
        defilement = ScrollView()
        defilement.add_widget(self.sortie)

        for w in (self.client, self.montant, self.echeance,
                  bouton_ajout, bouton_relance, defilement):
            self.add_widget(w)

    def ajouter(self, *args):
        try:
            datetime.strptime(self.echeance.text.strip(), "%Y-%m-%d")
            montant = float(self.montant.text.replace(",", "."))
        except ValueError:
            self.sortie.text = "Montant ou date invalide. Format de date : AAAA-MM-JJ."
            return
        self.factures.append({
            "client": self.client.text.strip(),
            "montant": montant,
            "echeance": self.echeance.text.strip(),
            "payee": False,
        })
        sauver(self.app, self.factures)
        self.client.text = self.montant.text = self.echeance.text = ""
        self.sortie.text = "Facture ajoutée."

    def afficher_relances(self, *args):
        retard = [
            f for f in self.factures
            if not f["payee"]
            and datetime.strptime(f["echeance"], "%Y-%m-%d").date() < date.today()
        ]
        if not retard:
            self.sortie.text = "Aucune facture en retard."
        else:
            self.sortie.text = "\n\n".join(message_relance(f) for f in retard)


class FacturesApp(App):
    def build(self):
        return Ecran(self)


if __name__ == "__main__":
    FacturesApp().run()
