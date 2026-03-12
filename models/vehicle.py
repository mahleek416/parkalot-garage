class Vehicle:
    def __init__(
        self,
        vehicle_id,
        registration_number,
        vehicle_type=None,
        customer_id=None
    ):
        self.vehicle_id = vehicle_id
        self.registration_number = registration_number
        self.vehicle_type = vehicle_type
        self.customer_id = customer_id

    def __str__(self):
        return (
            f"Vehicle({self.vehicle_id}) - {self.registration_number} | "
            f"type={self.vehicle_type} | customer_id={self.customer_id}"
        )