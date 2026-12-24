from datetime import datetime, timedelta, timezone
import jwt


class JWTManager:
    def __init__(
        self,
        private_key,
        public_key,
        algorithm="RS256",
        access_expiration=900,
        refresh_expiration=604800,
    ):
        # Llave privada en formato PEM: solo el servidor la tiene y sirve para firmar tokens
        self.private_key = private_key
        # Llave pública en formato PEM: sirve para comprobar que la firma del token es auténtica
        self.public_key = public_key
        # Algoritmo asimétrico (RSA + SHA-256) que exige par de llaves privada/pública
        self.algorithm = algorithm
        # Tiempo de vida del access token en segundos (900 s = 15 minutos)
        self.access_expiration = access_expiration
        # Tiempo de vida del refresh token en segundos (604800 s = 7 días)
        self.refresh_expiration = refresh_expiration

    def encode(self, data, expires_in):
        # Arma el contenido (payload) copiando `data` y agregando la fecha de expiración (`exp`) en UTC
        payload = {
            **data,
            "exp": datetime.now(timezone.utc) + timedelta(seconds=expires_in),
        }
        # Firma el payload con la llave privada y devuelve el JWT como string
        return jwt.encode(payload, self.private_key, algorithm=self.algorithm)

    def decode(self, token):
        try:
            # Verifica la firma con la llave pública y revisa que no haya expirado (`exp`)
            # `algorithms` va en lista para impedir que acepten un algoritmo distinto al esperado
            return jwt.decode(token, self.public_key, algorithms=[self.algorithm])
        except jwt.PyJWTError as error:
            # Si la firma no coincide, el token está corrupto o ya venció, devuelve None
            print(f"Token inválido: {error}")
            return None

    def generate_tokens(self, user_id):
        # Crea el token de acceso de corta duración para consumir endpoints protegidos
        access_token = self.encode(
            {"id": user_id, "type": "access"}, self.access_expiration
        )
        # Crea el token de refresco de larga duración para pedir un nuevo access token sin reloguear
        refresh_token = self.encode(
            {"id": user_id, "type": "refresh"}, self.refresh_expiration
        )
        # Retorna ambos tokens en una tupla (access_token, refresh_token)
        return access_token, refresh_token

    def decode_token(self, token, expected_type):
        # Primero valida firma y expiración usando `decode`
        decoded = self.decode(token)
        # Rechaza el token si falló la validación o si mandaron, por ejemplo, un refresh donde iba un access
        if decoded is None or decoded.get("type") != expected_type:
            return None
        # Devuelve el diccionario del payload ya verificado (con `id`, `type` y `exp`)
        return decoded
