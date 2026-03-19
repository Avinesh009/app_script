uvicorn app.main:app --reload

POST http://127.0.0.1:8000/login

curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c2VyMSIsImV4cCI6MTc3MzkyMDQ3OH0.8zpHtsP3RHOMVn-NcBD17UxP4OBRs6OWlm1JVXGkEU8" http://127.0.0.1:8000/analyze/pharmaceuticals   