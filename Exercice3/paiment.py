from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not self.verifier_luhn(numero):
            raise ValueError("Numéro de carte invalide.")
        if len(str(cvv)) != 3 or not str(cvv).isdigit():
            raise ValueError("CVV invalide.")

        self.numero = numero
        self.cvv = cvv

    @staticmethod
    def verifier_luhn(numero):
        numero = str(numero)
        if not numero.isdigit():
            return False

        chiffres = [int(c) for c in numero[::-1]]
        somme = 0

        for i, chiffre in enumerate(chiffres):
            if i % 2 == 1:
                chiffre *= 2
                if chiffre > 9:
                    chiffre -= 9
            somme += chiffre

        return somme % 10 == 0

    def payer(self):
        return f"Paiement par carte bancaire de {self._montant:.2f} € confirmé."


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse email invalide.")

        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement PayPal de {self._montant:.2f} € confirmé pour {self.email}."


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):
        return f"Paiement Crypto de {self._montant:.2f} € confirmé via {self.reseau}."


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(150, "4532015112830366", "123"),
        CarteBancaire(250, "6011000990139424", "456"),
        PayPal(100, "alice@gmail.com", "TOKEN123"),
        PayPal(200, "bob@gmail.com", "TOKEN456"),
        Crypto(300, "WALLET001", "BTC"),
        Crypto(500, "WALLET002", "ETH")
    ]

    traiter_paiements(paiements)