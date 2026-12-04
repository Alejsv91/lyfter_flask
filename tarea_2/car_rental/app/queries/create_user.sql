SET search_path TO lyfter_car_rental;

INSERT INTO lyfter_car_rental.users (
    name, last_name, email, username, password, birthdate, active_account, user_status_id
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
RETURNING id;
