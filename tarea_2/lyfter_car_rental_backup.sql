--
-- PostgreSQL database dump
--

\restrict YI9H4Coq40NkS18m7avGlLaQLHrrAVqTe7ZE8aamTMmILgpMtOeLx9ahxoy6Tqs

-- Dumped from database version 14.19 (Homebrew)
-- Dumped by pg_dump version 18.6

-- Started on 2026-12-04 11:59:30 CST

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 7 (class 2615 OID 16434)
-- Name: lyfter_car_rental; Type: SCHEMA; Schema: -; Owner: alejandrosolanovega
--

CREATE SCHEMA lyfter_car_rental;


ALTER SCHEMA lyfter_car_rental OWNER TO alejandrosolanovega;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 232 (class 1259 OID 16623)
-- Name: car_statuses; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.car_statuses (
    id integer NOT NULL,
    description character varying(30) NOT NULL
);


ALTER TABLE lyfter_car_rental.car_statuses OWNER TO alejandrosolanovega;

--
-- TOC entry 231 (class 1259 OID 16622)
-- Name: car_statuses_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.car_statuses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.car_statuses_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3894 (class 0 OID 0)
-- Dependencies: 231
-- Name: car_statuses_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.car_statuses_id_seq OWNED BY lyfter_car_rental.car_statuses.id;


--
-- TOC entry 226 (class 1259 OID 16550)
-- Name: cars; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.cars (
    id integer NOT NULL,
    model_id integer NOT NULL,
    car_status_id integer NOT NULL
);


ALTER TABLE lyfter_car_rental.cars OWNER TO alejandrosolanovega;

--
-- TOC entry 225 (class 1259 OID 16549)
-- Name: cars_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.cars_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.cars_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3895 (class 0 OID 0)
-- Dependencies: 225
-- Name: cars_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.cars_id_seq OWNED BY lyfter_car_rental.cars.id;


--
-- TOC entry 228 (class 1259 OID 16562)
-- Name: rental_statuses; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.rental_statuses (
    id integer NOT NULL,
    description character varying(30) NOT NULL
);


ALTER TABLE lyfter_car_rental.rental_statuses OWNER TO alejandrosolanovega;

--
-- TOC entry 227 (class 1259 OID 16561)
-- Name: loan_statuses_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.loan_statuses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.loan_statuses_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3896 (class 0 OID 0)
-- Dependencies: 227
-- Name: loan_statuses_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.loan_statuses_id_seq OWNED BY lyfter_car_rental.rental_statuses.id;


--
-- TOC entry 230 (class 1259 OID 16571)
-- Name: rentals; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.rentals (
    id integer NOT NULL,
    user_id integer NOT NULL,
    car_id integer NOT NULL,
    rental_status_id integer NOT NULL,
    start_date timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    expected_end_date timestamp without time zone NOT NULL,
    end_date timestamp without time zone
);


ALTER TABLE lyfter_car_rental.rentals OWNER TO alejandrosolanovega;

--
-- TOC entry 229 (class 1259 OID 16570)
-- Name: loans_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.loans_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.loans_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3897 (class 0 OID 0)
-- Dependencies: 229
-- Name: loans_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.loans_id_seq OWNED BY lyfter_car_rental.rentals.id;


--
-- TOC entry 222 (class 1259 OID 16529)
-- Name: makes; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.makes (
    id integer NOT NULL,
    make_name character varying(50) NOT NULL
);


ALTER TABLE lyfter_car_rental.makes OWNER TO alejandrosolanovega;

--
-- TOC entry 221 (class 1259 OID 16528)
-- Name: makes_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.makes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.makes_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3898 (class 0 OID 0)
-- Dependencies: 221
-- Name: makes_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.makes_id_seq OWNED BY lyfter_car_rental.makes.id;


--
-- TOC entry 224 (class 1259 OID 16538)
-- Name: models; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.models (
    id integer NOT NULL,
    model_name character varying(100) NOT NULL,
    fabrication_year integer NOT NULL,
    make_id integer NOT NULL
);


ALTER TABLE lyfter_car_rental.models OWNER TO alejandrosolanovega;

--
-- TOC entry 223 (class 1259 OID 16537)
-- Name: models_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.models_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.models_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3899 (class 0 OID 0)
-- Dependencies: 223
-- Name: models_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.models_id_seq OWNED BY lyfter_car_rental.models.id;


--
-- TOC entry 234 (class 1259 OID 16637)
-- Name: user_statuses; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.user_statuses (
    id integer NOT NULL,
    description character varying(50) NOT NULL
);


ALTER TABLE lyfter_car_rental.user_statuses OWNER TO alejandrosolanovega;

--
-- TOC entry 233 (class 1259 OID 16636)
-- Name: user_statuses_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.user_statuses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.user_statuses_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3900 (class 0 OID 0)
-- Dependencies: 233
-- Name: user_statuses_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.user_statuses_id_seq OWNED BY lyfter_car_rental.user_statuses.id;


--
-- TOC entry 220 (class 1259 OID 16515)
-- Name: users; Type: TABLE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE TABLE lyfter_car_rental.users (
    id integer NOT NULL,
    name character varying(50) NOT NULL,
    last_name character varying(50) NOT NULL,
    email character varying(100) NOT NULL,
    username character varying(50) NOT NULL,
    password character varying(255) NOT NULL,
    birthdate date NOT NULL,
    active_account boolean DEFAULT true NOT NULL,
    user_status_id integer DEFAULT 1 NOT NULL
);


ALTER TABLE lyfter_car_rental.users OWNER TO alejandrosolanovega;

--
-- TOC entry 219 (class 1259 OID 16514)
-- Name: users_id_seq; Type: SEQUENCE; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

CREATE SEQUENCE lyfter_car_rental.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lyfter_car_rental.users_id_seq OWNER TO alejandrosolanovega;

--
-- TOC entry 3901 (class 0 OID 0)
-- Dependencies: 219
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER SEQUENCE lyfter_car_rental.users_id_seq OWNED BY lyfter_car_rental.users.id;


--
-- TOC entry 3697 (class 2604 OID 16626)
-- Name: car_statuses id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.car_statuses ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.car_statuses_id_seq'::regclass);


--
-- TOC entry 3693 (class 2604 OID 16553)
-- Name: cars id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.cars ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.cars_id_seq'::regclass);


--
-- TOC entry 3691 (class 2604 OID 16532)
-- Name: makes id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.makes ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.makes_id_seq'::regclass);


--
-- TOC entry 3692 (class 2604 OID 16541)
-- Name: models id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.models ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.models_id_seq'::regclass);


--
-- TOC entry 3694 (class 2604 OID 16565)
-- Name: rental_statuses id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rental_statuses ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.loan_statuses_id_seq'::regclass);


--
-- TOC entry 3695 (class 2604 OID 16574)
-- Name: rentals id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rentals ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.loans_id_seq'::regclass);


--
-- TOC entry 3698 (class 2604 OID 16640)
-- Name: user_statuses id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.user_statuses ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.user_statuses_id_seq'::regclass);


--
-- TOC entry 3688 (class 2604 OID 16518)
-- Name: users id; Type: DEFAULT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.users ALTER COLUMN id SET DEFAULT nextval('lyfter_car_rental.users_id_seq'::regclass);


--
-- TOC entry 3886 (class 0 OID 16623)
-- Dependencies: 232
-- Data for Name: car_statuses; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.car_statuses VALUES (1, 'enabled');
INSERT INTO lyfter_car_rental.car_statuses VALUES (3, 'under maintenance');
INSERT INTO lyfter_car_rental.car_statuses VALUES (5, 'available');
INSERT INTO lyfter_car_rental.car_statuses VALUES (6, 'unavailable');
INSERT INTO lyfter_car_rental.car_statuses VALUES (4, 'active');


--
-- TOC entry 3880 (class 0 OID 16550)
-- Dependencies: 226
-- Data for Name: cars; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.cars VALUES (5, 5, 5);
INSERT INTO lyfter_car_rental.cars VALUES (6, 5, 5);
INSERT INTO lyfter_car_rental.cars VALUES (8, 5, 4);
INSERT INTO lyfter_car_rental.cars VALUES (7, 5, 4);
INSERT INTO lyfter_car_rental.cars VALUES (4, 5, 1);


--
-- TOC entry 3876 (class 0 OID 16529)
-- Dependencies: 222
-- Data for Name: makes; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.makes VALUES (2, 'Toyota');


--
-- TOC entry 3878 (class 0 OID 16538)
-- Dependencies: 224
-- Data for Name: models; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.models VALUES (5, 'Corolla', 2025, 2);


--
-- TOC entry 3882 (class 0 OID 16562)
-- Dependencies: 228
-- Data for Name: rental_statuses; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.rental_statuses VALUES (1, 'pending');
INSERT INTO lyfter_car_rental.rental_statuses VALUES (2, 'active');
INSERT INTO lyfter_car_rental.rental_statuses VALUES (3, 'completed');
INSERT INTO lyfter_car_rental.rental_statuses VALUES (4, 'overdue');
INSERT INTO lyfter_car_rental.rental_statuses VALUES (5, 'canceled');


--
-- TOC entry 3884 (class 0 OID 16571)
-- Dependencies: 230
-- Data for Name: rentals; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.rentals VALUES (2, 1, 5, 2, '2026-12-02 11:33:51.259948', '2026-12-03 11:33:51.259948', NULL);
INSERT INTO lyfter_car_rental.rentals VALUES (4, 2, 8, 2, '2026-12-04 11:44:03.773342', '2026-12-09 08:08:08', NULL);
INSERT INTO lyfter_car_rental.rentals VALUES (5, 2, 7, 2, '2026-12-04 11:44:18.796418', '2026-12-09 08:08:08', NULL);
INSERT INTO lyfter_car_rental.rentals VALUES (1, 2, 4, 5, '2026-12-02 11:33:51.259948', '2026-12-03 11:33:51.259948', '2026-12-04 11:51:11.410116');


--
-- TOC entry 3888 (class 0 OID 16637)
-- Dependencies: 234
-- Data for Name: user_statuses; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.user_statuses VALUES (1, 'Current');
INSERT INTO lyfter_car_rental.user_statuses VALUES (2, 'Delinquent');
INSERT INTO lyfter_car_rental.user_statuses VALUES (3, 'Disabled');


--
-- TOC entry 3874 (class 0 OID 16515)
-- Dependencies: 220
-- Data for Name: users; Type: TABLE DATA; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

INSERT INTO lyfter_car_rental.users VALUES (2, 'Ana', 'Vargas', 'ana.vargas@hotmail.com', 'avargas', 'Pass2024#2', '1988-11-23', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (4, 'Maria', 'Rodriguez', 'maria.rodriguez@gmail.com', 'mrodriguez', 'Pass2024#4', '1992-08-30', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (5, 'Jose', 'Gomez', 'jose.gomez@outlook.com', 'jgomez', 'Pass2024#5', '1985-03-19', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (6, 'Laura', 'Jimenez', 'laura.jimenez@gmail.com', 'ljimenez', 'Pass2024#6', '1998-07-12', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (7, 'Diego', 'Castillo', 'diego.castillo@empresa.com', 'dcastillo', 'Pass2024#7', '1991-12-05', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (8, 'Sofia', 'Morales', 'sofia.morales@gmail.com', 'smorales', 'Pass2024#8', '2000-01-25', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (9, 'Andres', 'Rojas', 'andres.rojas@hotmail.com', 'arojas', 'Pass2024#9', '1987-09-14', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (10, 'Valeria', 'Castro', 'valeria.castro@gmail.com', 'vcastro', 'Pass2024#10', '1996-04-18', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (11, 'Jorge', 'Herrera', 'jorge.herrera@yahoo.com', 'jherrera', 'Pass2024#11', '1982-06-22', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (12, 'Camila', 'Navarro', 'camila.navarro@gmail.com', 'cnavarro', 'Pass2024#12', '1999-10-03', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (13, 'Ricardo', 'Salazar', 'ricardo.salazar@outlook.com', 'rsalazar', 'Pass2024#13', '1993-02-28', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (14, 'Paula', 'Solis', 'paula.solis@gmail.com', 'psolis', 'Pass2024#14', '1994-11-11', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (15, 'Fernando', 'Araya', 'fernando.araya@empresa.com', 'faraya', 'Pass2024#15', '1989-08-07', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (16, 'Daniela', 'Chaves', 'daniela.chaves@gmail.com', 'dchaves', 'Pass2024#16', '2001-05-19', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (17, 'Miguel', 'Alvarez', 'miguel.alvarez@hotmail.com', 'malvarez', 'Pass2024#17', '1986-12-30', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (18, 'Gabriela', 'Mora', 'gabriela.mora@gmail.com', 'gmora', 'Pass2024#18', '1997-03-09', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (19, 'Alejandro', 'Quesada', 'alejandro.quesada@yahoo.com', 'aquesada', 'Pass2024#19', '1990-09-21', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (20, 'Natalia', 'Cordero', 'natalia.cordero@gmail.com', 'ncordero', 'Pass2024#20', '1995-06-15', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (21, 'Esteban', 'Brenes', 'esteban.brenes@outlook.com', 'ebrenes', 'Pass2024#21', '1991-01-08', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (22, 'Lucia', 'Soto', 'lucia.soto@gmail.com', 'lsoto', 'Pass2024#22', '1998-04-27', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (23, 'Kevin', 'Calderon', 'kevin.calderon@hotmail.com', 'kcalderon', 'Pass2024#23', '2002-08-14', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (24, 'Andrea', 'Vega', 'andrea.vega@gmail.com', 'avega', 'Pass2024#24', '1984-10-19', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (25, 'Oscar', 'Pacheco', 'oscar.pacheco@empresa.com', 'opacheco', 'Pass2024#25', '1988-02-03', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (26, 'Mariana', 'Campos', 'mariana.campos@gmail.com', 'mcampos', 'Pass2024#26', '1993-07-29', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (27, 'Roberto', 'Monge', 'roberto.monge@yahoo.com', 'rmonge', 'Pass2024#27', '1980-11-16', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (28, 'Elena', 'Aguilar', 'elena.aguilar@gmail.com', 'eaguilar', 'Pass2024#28', '1996-12-12', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (29, 'David', 'Zuniga', 'david.zuniga@outlook.com', 'dzuniga', 'Pass2024#29', '1992-05-04', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (30, 'Carolina', 'Acuna', 'carolina.acuna@gmail.com', 'cacuna', 'Pass2024#30', '1999-09-09', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (31, 'Hector', 'Mendez', 'hector.mendez@hotmail.com', 'hmendez', 'Pass2024#31', '1987-01-31', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (32, 'Adriana', 'Porras', 'adriana.porras@gmail.com', 'aporras', 'Pass2024#32', '1994-06-18', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (33, 'Sebastian', 'Urena', 'sebastian.urena@empresa.com', 'surena', 'Pass2024#33', '2000-10-25', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (34, 'Monica', 'Guzman', 'monica.guzman@gmail.com', 'mguzman', 'Pass2024#34', '1991-03-14', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (35, 'Pablo', 'Ramos', 'pablo.ramos@yahoo.com', 'pramos', 'Pass2024#35', '1985-08-22', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (36, 'Silvia', 'Salas', 'silvia.salas@gmail.com', 'ssalas', 'Pass2024#36', '1997-11-05', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (37, 'Mauricio', 'Reyes', 'mauricio.reyes@outlook.com', 'mreyes', 'Pass2024#37', '1989-04-11', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (38, 'Jimena', 'Ortiz', 'jimena.ortiz@gmail.com', 'jortiz', 'Pass2024#38', '2003-02-17', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (39, 'Cristian', 'Villalobos', 'cristian.villalobos@hotmail.com', 'cvillalobos', 'Pass2024#39', '1993-12-24', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (40, 'Melissa', 'Esquivel', 'melissa.esquivel@gmail.com', 'mesquivel', 'Pass2024#40', '1995-07-08', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (41, 'Gabriel', 'Alpizar', 'gabriel.alpizar@empresa.com', 'galpizar', 'Pass2024#41', '1986-09-30', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (42, 'Tatiana', 'Madrigal', 'tatiana.madrigal@gmail.com', 'tmadrigal', 'Pass2024#42', '1998-01-13', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (43, 'Rafael', 'Chacon', 'rafael.chacon@yahoo.com', 'rchacon', 'Pass2024#43', '1983-05-26', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (44, 'Veronica', 'Barrantes', 'veronica.barrantes@gmail.com', 'vbarrantes', 'Pass2024#44', '1992-10-07', false, 1);
INSERT INTO lyfter_car_rental.users VALUES (45, 'Eduardo', 'Fonseca', 'eduardo.fonseca@outlook.com', 'efonseca', 'Pass2024#45', '1990-06-02', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (46, 'Rebeca', 'Quiros', 'rebeca.quiros@gmail.com', 'rquiros', 'Pass2024#46', '1996-08-19', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (47, 'Alonso', 'Sanabria', 'alonso.sanabria@hotmail.com', 'asanabria', 'Pass2024#47', '1994-03-28', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (48, 'Diana', 'Granados', 'diana.granados@gmail.com', 'dgranados', 'Pass2024#48', '2001-11-15', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (49, 'Marco', 'Arias', 'marco.arias@empresa.com', 'marias', 'Pass2024#49', '1988-04-04', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (50, 'Irene', 'Solano', 'irene.solano@gmail.com', 'isolano', 'Pass2024#50', '1999-12-20', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (53, 'Eva', 'Solano', 'evaS@gmail.com', 'Abcd12345/!', 'MiPassword123!', '2021-09-14', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (54, 'Alejandro', 'Solano', 'aletest3@gmail.com', 'new_username4', 'Abcd1234', '1991-01-09', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (1, 'Carlos', 'Mendoza', 'carlos.mendoza@gmail.com', 'cmendoza', 'Pass2024#1', '1990-05-14', true, 2);
INSERT INTO lyfter_car_rental.users VALUES (56, 'Enzo', 'Solano', 'enzoTest@gmail.com', 'enzUserTest02', 'Abcde1234', '1991-01-09', true, 1);
INSERT INTO lyfter_car_rental.users VALUES (3, 'Luis', 'Fernandez', 'luis.fernandez@yahoo.com', 'lfernandez', 'Pass2024#3', '1995-02-10', false, 2);


--
-- TOC entry 3902 (class 0 OID 0)
-- Dependencies: 231
-- Name: car_statuses_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.car_statuses_id_seq', 6, true);


--
-- TOC entry 3903 (class 0 OID 0)
-- Dependencies: 225
-- Name: cars_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.cars_id_seq', 8, true);


--
-- TOC entry 3904 (class 0 OID 0)
-- Dependencies: 227
-- Name: loan_statuses_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.loan_statuses_id_seq', 5, true);


--
-- TOC entry 3905 (class 0 OID 0)
-- Dependencies: 229
-- Name: loans_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.loans_id_seq', 5, true);


--
-- TOC entry 3906 (class 0 OID 0)
-- Dependencies: 221
-- Name: makes_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.makes_id_seq', 2, true);


--
-- TOC entry 3907 (class 0 OID 0)
-- Dependencies: 223
-- Name: models_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.models_id_seq', 5, true);


--
-- TOC entry 3908 (class 0 OID 0)
-- Dependencies: 233
-- Name: user_statuses_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.user_statuses_id_seq', 3, true);


--
-- TOC entry 3909 (class 0 OID 0)
-- Dependencies: 219
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

SELECT pg_catalog.setval('lyfter_car_rental.users_id_seq', 56, true);


--
-- TOC entry 3720 (class 2606 OID 16630)
-- Name: car_statuses car_statuses_description_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.car_statuses
    ADD CONSTRAINT car_statuses_description_key UNIQUE (description);


--
-- TOC entry 3722 (class 2606 OID 16628)
-- Name: car_statuses car_statuses_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.car_statuses
    ADD CONSTRAINT car_statuses_pkey PRIMARY KEY (id);


--
-- TOC entry 3712 (class 2606 OID 16555)
-- Name: cars cars_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.cars
    ADD CONSTRAINT cars_pkey PRIMARY KEY (id);


--
-- TOC entry 3714 (class 2606 OID 16569)
-- Name: rental_statuses loan_statuses_description_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rental_statuses
    ADD CONSTRAINT loan_statuses_description_key UNIQUE (description);


--
-- TOC entry 3716 (class 2606 OID 16567)
-- Name: rental_statuses loan_statuses_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rental_statuses
    ADD CONSTRAINT loan_statuses_pkey PRIMARY KEY (id);


--
-- TOC entry 3718 (class 2606 OID 16577)
-- Name: rentals loans_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rentals
    ADD CONSTRAINT loans_pkey PRIMARY KEY (id);


--
-- TOC entry 3706 (class 2606 OID 16536)
-- Name: makes makes_make_name_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.makes
    ADD CONSTRAINT makes_make_name_key UNIQUE (make_name);


--
-- TOC entry 3708 (class 2606 OID 16534)
-- Name: makes makes_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.makes
    ADD CONSTRAINT makes_pkey PRIMARY KEY (id);


--
-- TOC entry 3710 (class 2606 OID 16543)
-- Name: models models_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.models
    ADD CONSTRAINT models_pkey PRIMARY KEY (id);


--
-- TOC entry 3724 (class 2606 OID 16644)
-- Name: user_statuses user_statuses_description_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.user_statuses
    ADD CONSTRAINT user_statuses_description_key UNIQUE (description);


--
-- TOC entry 3726 (class 2606 OID 16642)
-- Name: user_statuses user_statuses_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.user_statuses
    ADD CONSTRAINT user_statuses_pkey PRIMARY KEY (id);


--
-- TOC entry 3700 (class 2606 OID 16525)
-- Name: users users_email_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- TOC entry 3702 (class 2606 OID 16523)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 3704 (class 2606 OID 16527)
-- Name: users users_username_key; Type: CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.users
    ADD CONSTRAINT users_username_key UNIQUE (username);


--
-- TOC entry 3729 (class 2606 OID 16631)
-- Name: cars cars_car_status_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.cars
    ADD CONSTRAINT cars_car_status_id_fkey FOREIGN KEY (car_status_id) REFERENCES lyfter_car_rental.car_statuses(id) ON DELETE CASCADE;


--
-- TOC entry 3730 (class 2606 OID 16556)
-- Name: cars cars_model_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.cars
    ADD CONSTRAINT cars_model_id_fkey FOREIGN KEY (model_id) REFERENCES lyfter_car_rental.models(id) ON DELETE CASCADE;


--
-- TOC entry 3731 (class 2606 OID 16583)
-- Name: rentals loans_car_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rentals
    ADD CONSTRAINT loans_car_id_fkey FOREIGN KEY (car_id) REFERENCES lyfter_car_rental.cars(id) ON DELETE CASCADE;


--
-- TOC entry 3732 (class 2606 OID 16588)
-- Name: rentals loans_loan_status_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rentals
    ADD CONSTRAINT loans_loan_status_id_fkey FOREIGN KEY (rental_status_id) REFERENCES lyfter_car_rental.rental_statuses(id) ON DELETE CASCADE;


--
-- TOC entry 3733 (class 2606 OID 16578)
-- Name: rentals loans_user_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.rentals
    ADD CONSTRAINT loans_user_id_fkey FOREIGN KEY (user_id) REFERENCES lyfter_car_rental.users(id) ON DELETE CASCADE;


--
-- TOC entry 3728 (class 2606 OID 16544)
-- Name: models models_make_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.models
    ADD CONSTRAINT models_make_id_fkey FOREIGN KEY (make_id) REFERENCES lyfter_car_rental.makes(id) ON DELETE CASCADE;


--
-- TOC entry 3727 (class 2606 OID 16646)
-- Name: users users_user_status_id_fkey; Type: FK CONSTRAINT; Schema: lyfter_car_rental; Owner: alejandrosolanovega
--

ALTER TABLE ONLY lyfter_car_rental.users
    ADD CONSTRAINT users_user_status_id_fkey FOREIGN KEY (user_status_id) REFERENCES lyfter_car_rental.user_statuses(id);


-- Completed on 2026-12-04 11:59:30 CST

--
-- PostgreSQL database dump complete
--

\unrestrict YI9H4Coq40NkS18m7avGlLaQLHrrAVqTe7ZE8aamTMmILgpMtOeLx9ahxoy6Tqs

