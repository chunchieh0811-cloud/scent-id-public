class BillingGateway:

    def calculate_usage(self, calls):
        return calls * 0.01

if __name__ == "__main__":
    gateway = BillingGateway()
    print(gateway.calculate_usage(100))
