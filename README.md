# Credit Default API

An API that predicts the probability that a credit card customer will default,
and decides whether to approve them or refer them for human review.

**Built with:** XGBoost, FastAPI, Pydantic, pytest, Docker

## Run it

```bash
docker build -t credit-risk-api:1.0 .
docker run -p 8000:8000 credit-risk-api:1.0
```

Then open http://localhost:8000/docs

## Example

Request to `POST /predict`:

```json
{"LIMIT_BAL": 50000, "AGE": 30, "PAY_0": 2, "PAY_2": 2, "BILL_AMT1": 45000, "PAY_AMT1": 0}
```

Response:

```json
{"probability_of_default": 0.711, "decision": "refer", "threshold": 0.16}
```

## Design choices

- **Threshold of 0.16, not 0.5:** missing a defaulter costs more than an extra review.
- **Input limits:** impossible values are rejected before they reach the model.
- **Tests:** cover health, bad input, and that a late payer scores riskier than an on-time payer.

## Limits

This version uses six features and is a learning project, not a real lending tool.

## Live demo

https://credit-risk-api.happyhill-de332810.eastasia.azurecontainerapps.io/docs

The first request can take up to a minute, because the app shuts down when idle.
