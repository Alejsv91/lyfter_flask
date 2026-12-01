SET search_path TO lyfter_car_rental;

INSERT INTO lyfter_car_rental.rentals (user_id, car_id, rental_status_id)
	VALUES (%s, %s, %s)
RETURNING id;