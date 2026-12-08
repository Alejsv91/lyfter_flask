UPDATE lyfter_car_rental.rentals
SET rental_status_id = %s, --1
    end_date = NOW()
WHERE id = %s; --2

UPDATE lyfter_car_rental.cars
SET car_status_id = %s --3
WHERE id = %s; --4