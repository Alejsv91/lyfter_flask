
SELECT c.id, c.car_status_id, cs.description, c.model_id, m.model_name
FROM lyfter_car_rental.cars c
JOIN lyfter_car_rental.car_statuses cs ON cs.id = c.car_status_id
JOIN lyfter_car_rental.models m ON m.id = c.model_id
WHERE c.model_id = %s;