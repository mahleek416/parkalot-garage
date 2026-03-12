class Customer:
    def __init__(
        self,
        customer_id,
        first_name,
        last_name,
        email,
        phone=None,
        customer_type=None,
        account_status="active"
    ):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.customer_type = customer_type
        self.account_status = account_status

    def __str__(self):
        return (
            f"Customer({self.customer_id}) - {self.first_name} {self.last_name} | "
            f"{self.email} | {self.customer_type} | status={self.account_status}"
        )