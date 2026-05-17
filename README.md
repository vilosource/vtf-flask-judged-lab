# Interstellar Cargo Manifest

A Flask REST API for tracking cargo aboard the interstellar freighter *Horizon's Edge*.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Service

```bash
python app.py
```

By default, the service runs on `http://127.0.0.1:5000`.

## Endpoints

### `GET /`

Get service information.

**Response (200):**
```json
{
  "service": "Interstellar Cargo Manifest",
  "version": "1.0.0",
  "tagline": "Tracking cargo across the galaxy"
}
```

### `GET /health`

Health check endpoint.

**Response (200):**
```json
{
  "status": "ok"
}
```

### `POST /cargo`

Create a new cargo manifest entry.

**Request Body:**
```json
{
  "name": "Quantium Ore",
  "mass_kg": 1500,
  "destination": "Mars Colony 4"
}
```

**Response (201):**
```json
{
  "id": 1,
  "name": "Quantium Ore",
  "mass_kg": 1500,
  "destination": "Mars Colony 4"
}
```

**Validation Errors:**
- Missing `name` → `400 Bad Request`
- `mass_kg` ≤ 0 → `400 Bad Request`

### `GET /cargo`

List all cargo manifest entries.

**Query Parameters:**
- `destination` (optional) — filter by destination

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "Quantium Ore",
    "mass_kg": 1500,
    "destination": "Mars Colony 4"
  },
  {
    "id": 2,
    "name": "Hydrogen Fuel Cells",
    "mass_kg": 500,
    "destination": "Europa Outpost"
  }
]
```

### `GET /cargo/<id>`

Get a specific cargo entry by ID.

**Response (200):**
```json
{
  "id": 1,
  "name": "Quantium Ore",
  "mass_kg": 1500,
  "destination": "Mars Colony 4"
}
```

**Not Found (404):** Returned if the ID does not exist.

### `PUT /cargo/<id>`

Update a cargo entry. Only provided fields are updated.

**Request Body:**
```json
{
  "name": "Refined Quantium",
  "mass_kg": 1200
}
```

**Response (200):**
```json
{
  "id": 1,
  "name": "Refined Quantium",
  "mass_kg": 1200,
  "destination": "Mars Colony 4"
}
```

**Not Found (404):** Returned if the ID does not exist.

### `DELETE /cargo/<id>`

Delete a cargo entry.

**Response:** `204 No Content`

**Not Found (404):** Returned if the ID does not exist.

## Example Usage

```bash
# Create cargo
curl -X POST http://127.0.0.1:5000/cargo \n  -H "Content-Type: application/json" \n  -d '{"name":"Dilithium Crystals","mass_kg":250,"destination":"Vega Station"}'

# List all cargo
curl http://127.0.0.1:5000/cargo

# Filter by destination
curl "http://127.0.0.1:5000/cargo?destination=Vega Station"

# Get specific cargo
curl http://127.0.0.1:5000/cargo/1

# Update cargo
curl -X PUT http://127.0.0.1:5000/cargo/1 \n  -H "Content-Type: application/json" \n  -d '{"mass_kg":300}'

# Delete cargo
curl -X DELETE http://127.0.0.1:5000/cargo/1
```