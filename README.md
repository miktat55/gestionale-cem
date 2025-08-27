# Gestionale Cloud – MVP (Preventivi, Magazzino, Produzione)
Stack: **Django 5 + DRF + JWT + PostgreSQL + Docker Compose**
## Moduli inclusi
- **Preventivi**: Quote + Items, stati (bozza, inviato, accettato, rifiutato)
- **Magazzino**: Location, Movimenti, inventario (on hand)
- **Produzione**: Distinte base (BOM), Ordini di lavoro (WorkOrder) con materiali
- **Auth**: JWT; gruppi `sales`, `warehouse`, `production`, admin
## Avvio locale (Docker)
```bash
cp backend/.env.sample backend/.env
docker compose up --build
```
Apri:
- API Docs: http://localhost:8000/api/docs/
- Admin:   http://localhost:8000/admin/  (usa le credenziali .env)
## Login API (JWT)
1) POST `http://localhost:8000/api/token/` con JSON:
```json
{"username":"admin@example.com","password":"admin123"}
```
2) Usa `access` come Bearer token per chiamare le API.
## Endpoints principali
- `/api/customers/`
- `/api/products/`
- `/api/bom/`
- `/api/quotes/` (+ nested items) e `POST /api/quotes/{id}/set_status/`
- `/api/locations/`
- `/api/moves/`
- `/api/inventory/` (stock attuale per prodotto)
- `/api/workorders/` e `POST /api/workorders/{id}/set_status/`
## Ruoli suggeriti (4 utenti)
- **admin@example.com / admin123** → tutto
- **sales@example.com / sales123** → Preventivi
- **warehouse@example.com / warehouse123** → Magazzino
- **production@example.com / production123** → Produzione
> Cambia subito le password in produzione.
## Deploy cloud (es. Render/Railway)
- Crea un servizio Docker dal repo con questi env (come in `.env`):
  - `SECRET_KEY` (valore lungo e segreto)
  - `DEBUG=0`
  - `ALLOWED_HOSTS=tuo-dominio.com`
  - `POSTGRES_*` puntando al DB managed del provider
- Command: `/bin/bash /app/entrypoint.sh`
