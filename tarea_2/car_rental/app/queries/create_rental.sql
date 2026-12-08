WITH new_rental AS (
	--Creating rental
    INSERT INTO lyfter_car_rental.rentals (user_id, car_id, rental_status_id, expected_rental_end_date)
    VALUES (%s, %s, %s, %s) -- 1: user_id, 2: car_id, 3: rental_status_id, 4: expected_rental_end_date
    RETURNING id, car_id
)
-- Updating car status
UPDATE lyfter_car_rental.cars
SET car_status_id = %s -- 5: car_status_id
FROM new_rental
WHERE lyfter_car_rental.cars.id = new_rental.car_id
RETURNING new_rental.id;
