from datetime import datetime, timedelta

from services.garage_service import create_garage
from services.parking_space_service import create_space
from services.vehicle_service import create_vehicle
from services.reservation_service import (
    create_reservation,
    get_reservation_by_id,
    delete_reservation
)


def main():
    # Create base data
    garage_id = create_garage("Logic Garage", "London", 50)
    space_id = create_space(garage_id, 1, "B1")
    vehicle_id = create_vehicle("XYZ-999", "SUV", 1)

    print(f"Garage={garage_id}, Space={space_id}, Vehicle={vehicle_id}")

    start = datetime.now()
    end = start + timedelta(hours=2)

    # CREATE RESERVATION
    reservation_id = create_reservation(
        start,
        end,
        "short-term",
        vehicle_id,
        space_id
    )

    print("Reservation created:", reservation_id)

    # READ
    print("\n--- READ ---")
    print(get_reservation_by_id(reservation_id))

    # DELETE
    print("\n--- DELETE ---")
    delete_reservation(reservation_id)
    print("Reservation removed.")


if __name__ == "__main__":
    main()