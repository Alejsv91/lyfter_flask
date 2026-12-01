UPDATE lyfter_car_rental.cars
SET car_status_id = %s
WHERE id = %s
RETURNING id, car_status_id;