# Cartoon Video Factory

A cloud-first production system for original short-form animated comedy. The initial milestone provides a usable control plane, job tracking, a provider adapter boundary, and deployment configuration. It is designed to run entirely in managed cloud services; no local Mac setup is required.

## Current milestone

- FastAPI web app with a lightweight dashboard and health endpoint
- SQLite for local preview; PostgreSQL-ready database URL for deployment
- Story/script generation interface with a safe deterministic demo provider
- Video generation provider interface (no paid generation is triggered by default)
- Job lifecycle: queued → running → completed / failed
- Cost and provider metadata stored per job
- Docker and Render deployment manifests
- Cloud object-storage settings documented for Cloudflare R2 / S3-compatible storage

**Important:** This scaffold does not yet create finished animation clips or publish to YouTube. Connect and configure paid AI providers and storage first. Publishing is intentionally disabled until a channel is connected and publishing settings are approved.

## Run in a cloud service

1. Push this repository to GitHub.
2. In Render, create a new **Web Service** from this repository.
3. Render detects `render.yaml`; use the generated settings.
4. Set `APP_SECRET_KEY` to a long random value.
5. Set `DATABASE_URL` to a managed PostgreSQL connection string for persistent production data.
6. Deploy. Open `/health` to verify the service and `/` for the dashboard.

For a no-code deployment walkthrough and provider setup, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## First three-video milestone

Use the dashboard/API to create three demo jobs. Demo mode records scripts and workflow states without spending on video generation. Once the end-to-end job lifecycle is verified, configure a video provider, set a monthly spend cap, and run a single paid test before scaling.

## API

- `GET /` — dashboard
- `GET /health` — health check
- `GET /api/jobs` — list recent jobs
- `POST /api/jobs` — create a job
- `GET /api/jobs/{job_id}` — job detail
- `POST /api/jobs/{job_id}/run` — run demo pipeline

See [docs/API.md](docs/API.md).

## Configuration

Copy values from `.env.example` into your cloud provider's environment settings. Never commit API keys or credentials.

## Originality and platform safety

Create original characters, scripts, voices, and scenes. Do not imitate protected characters or use unlicensed music/assets. Set YouTube's audience designation accurately; content made primarily for children may require the appropriate Made for Kids designation. Avoid repetitive, mass-produced uploads. Automated publishing is not enabled in this milestone.

## License

Private project scaffold. Add a license before public redistribution.
