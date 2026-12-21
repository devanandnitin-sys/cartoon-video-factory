# API reference

Interactive API documentation is available at `/docs` after deployment.

## Health
`GET /health`

## List jobs
`GET /api/jobs`

Returns up to 100 most recent jobs.

## Create job
`POST /api/jobs`

Request:
```json
{
  "title": "The Great Banana Mix-Up",
  "concept": "A turtle helps a panda at a fruit stall..."
}
```

## Job details
`GET /api/jobs/{job_id}`

## Run demo pipeline
`POST /api/jobs/{job_id}/run`

Available only while `DEMO_MODE=true`. Generates a structured sample script and marks the job complete. It does not create a video or call paid providers.
