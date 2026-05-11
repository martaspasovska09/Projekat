#  petapi

REST API za udomljavanje ljubimaca. Flask + PostgreSQL + Swagger.

##  Pokretanje

### Docker (preporučeno)
```bash
docker compose up --build
```

### Lokalno
```bash
pip install -r requirements.txt
cd src
python app.py
```

---

##  URL-ovi

| Servis | URL |
|--------|-----|
| API | `http://localhost:5001` |
| PostgreSQL | `localhost:5432` |

**DB kredencijali:** `petapi` / `petapi123`

---

##  API Endpoints

- `GET /api/pets` - Lista svih ljubimaca
- `POST /api/pets` - Dodaj ljubimca
- `PATCH /api/pets/{id}` - Izmeni postojeceg ljubimca na osnovu ID-a
- `DELETE /api/pets/{id}` - Obrisi postojeceg ljubimca na osnovu ID-a

Kompletan opis na Swagger UI: `http://localhost:5001/api/ui/`

---

##  Zavisnosti

```
flask, connexion, flask-sqlalchemy, sqlalchemy, openalchemy, psycopg2-binary, flask-cors
```

Vidi `requirements.txt` za sve zavisnosti.

---

##  Struktura projekta

```
src/
├── app.py           # Glavna aplikacija
├── api.py           # API operacije
├── database.py      # DB konfiguracija
├── models.py        # Modeli (auto-generisano)
├── petapi.yaml    # OpenAPI specifikacija
└── swagger.py       # Swagger UI
```

