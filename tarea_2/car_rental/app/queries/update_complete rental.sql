UPDATE lyfter_car_rental.rentals
SET rental_status_id = %s,
    rental_end_date = NOW()
WHERE id = %s;

UPDATE lyfter_car_rental.cars
SET car_status_id = %s
WHERE id = %s;