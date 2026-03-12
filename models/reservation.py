class Reservation:
    def __init__(
        self,
        reservation_id,
        start_time,
        end_time,
        reservation_type,
        vehicle_id,
        parking_space_id,
        contract_id
    ):
        self.reservation_id = reservation_id
        self.start_time = start_time
        self.end_time = end_time
        self.reservation_type = reservation_type
        self.vehicle_id = vehicle_id
        self.parking_space_id = parking_space_id
        self.contract_id = contract_id

    def __str__(self):
        return (
            f"Reservation({self.reservation_id}) | "
            f"Vehicle={self.vehicle_id} | "
            f"Space={self.parking_space_id} | "
            f"{self.start_time} → {self.end_time} | "
            f"Type={self.reservation_type}"
        )