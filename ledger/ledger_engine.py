class Ledger:

    def append_event(self, event):
        print("event logged")

if __name__ == "__main__":
    ledger = Ledger()
    ledger.append_event({"type":"verify"})
