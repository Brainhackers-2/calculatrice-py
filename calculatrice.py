import tkinter as tk

class Calculatrice:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculatrice")
        self.root.resizable(False, False)
        self.root.configure(bg="#2b2b2b")

        self.expression = ""

        # Affichage
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 28, "bold"),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            justify="right",
            state="readonly",
            readonlybackground="#1e1e1e",
        )
        display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=15, sticky="ew")

        # Disposition des boutons
        boutons = [
            ["C", "±", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["0", ".", "⌫", "="],
        ]

        for i, ligne in enumerate(boutons):
            for j, texte in enumerate(ligne):
                self.creer_bouton(texte, i + 1, j)

    def creer_bouton(self, texte, ligne, colonne):
        if texte in ("÷", "×", "−", "+", "="):
            bg, fg = "#ff9f0a", "white"
        elif texte in ("C", "±", "%"):
            bg, fg = "#505050", "white"
        else:
            bg, fg = "#3a3a3a", "white"

        btn = tk.Button(
            self.root,
            text=texte,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg=fg,
            activebackground="#ffa733" if texte in ("÷", "×", "−", "+", "=") else "#666",
            activeforeground="white",
            bd=0,
            relief="flat",
            cursor="hand2",
            command=lambda t=texte: self.action(t),
        )
        btn.grid(row=ligne, column=colonne, padx=5, pady=5, ipadx=10, ipady=15, sticky="ew")
        self.root.grid_columnconfigure(colonne, weight=1)

    def action(self, texte):
        if texte == "C":
            self.expression = ""
            self.display_var.set("0")

        elif texte == "⌫":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression if self.expression else "0")

        elif texte == "±":
            try:
                val = float(self.expression) * -1
                self.expression = str(int(val) if val == int(val) else val)
                self.display_var.set(self.expression)
            except:
                pass

        elif texte == "%":
            try:
                val = float(self.expression) / 100
                self.expression = str(int(val) if val == int(val) else val)
                self.display_var.set(self.expression)
            except:
                pass

        elif texte == "=":
            try:
                expr = self.expression.replace("÷", "/").replace("×", "*").replace("−", "-")
                resultat = eval(expr)
                self.display_var.set(int(resultat) if resultat == int(resultat) else resultat)
                self.expression = str(resultat)
            except:
                self.display_var.set("Erreur")
                self.expression = ""

        else:
            symbole = {"÷": "/", "×": "*", "−": "-"}.get(texte, texte)
            self.expression += symbole
            self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculatrice(root)
    root.mainloop()
