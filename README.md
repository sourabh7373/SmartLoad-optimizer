# SmartLoad Optimization API

## How to run

```bash
git clone <your-repo>
cd smartload-optimizer
docker compose up --build
```

Service will be available at:

```
http://localhost:8080
```

---

## Call the API

### Endpoint

```
POST /api/v1/load-optimizer/optimize
```

### Example Request

Create a file `sample.json` with the following content:

```json
{
  "truck": {
    "id": "truck-123",
    "max_weight_lbs": 44000,
    "max_volume_cuft": 3000
  },
  "orders": [
    {
      "id": "ord-001",
      "payout_cents": 250000,
      "weight_lbs": 18000,
      "volume_cuft": 1200,
      "origin": "Los Angeles, CA",
      "destination": "Dallas, TX",
      "pickup_date": "2025-12-05",
      "delivery_date": "2025-12-09",
      "is_hazmat": false
    }
  ]
}
```

### API Call

```bash
curl -X POST http://localhost:8080/api/v1/load-optimizer/optimize \
-H "Content-Type: application/json" \
-d @sample.json
```
