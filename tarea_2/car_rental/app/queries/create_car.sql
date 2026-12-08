SET search_path TO lyfter_car_rental;

INSERT INTO lyfter_car_rental.cars (model_id, car_status_id)
	VALUES (%s, %s)
RETURNING id;