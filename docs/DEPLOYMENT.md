# Cloud deployment and setup

This project is designed to run in a managed cloud service. You do not need to install Python, Docker, FFmpeg, or developer tools on your Mac.

## 1. Deploy the web application

1. Open Render and sign in.
2. Select **New** → **Blueprint**.
3. Connect GitHub and choose `devanandnitin-sys/cartoon-video-factory`.
4. Review the services defined in `render.yaml`, then apply.
5. In the web service environment, confirm `APP_SECRET_KEY` is generated and a managed PostgreSQL database is linked.
6. Wait for the deploy to finish, then open the service URL and visit `/health`.

The Render plan and database tier are starter settings and may incur charges. Review the current estimate in Render before confirming.

## 2. Keep demo mode on initially

`DEMO_MODE=true` means the app tests job creation and story drafting with a deterministic provider. It does not call paid services or create video files. Use this to verify that the cloud service and database work.

## 3. Choose AI providers before enabling paid generation

Provider integrations are deliberately not hard-wired to an assumed vendor. For a production integration, confirm:
- supported API and commercial-use terms
- 9:16 output support and clip duration
- character/reference-image consistency features
- audio generation and licensing
- price per second / per clip and credit expiry
- rate limits, concurrency, cancellation, and webhooks

Then add the integration in `app/providers.py` and store credentials only in the cloud service's secret environment variables. Never commit keys to GitHub.

## 4. Configure object storage

Create a private bucket in Cloudflare R2 or another S3-compatible service. Add these environment variables in Render:
- `STORAGE_ENDPOINT_URL`
- `STORAGE_BUCKET`
- `STORAGE_ACCESS_KEY_ID`
- `STORAGE_SECRET_ACCESS_KEY`
- `STORAGE_REGION=auto`

Use private objects and signed URLs for review. Add lifecycle rules to delete temporary/intermediate clips after the retention period you choose.

## 5. Budget guardrails

The target budget is ₹10,000–₹20,000 per month. This is a spending ceiling, not a promise that 90 premium animated videos can be generated within it. Track actual provider spend per finished video. Start with one paid test, then measure cost, reject rate, retries, and render/storage charges before scaling to three videos per day.

## 6. Publishing

YouTube publishing is intentionally disabled. Before enabling it:
- connect the correct channel and test with a private/unlisted upload
- verify title, description, thumbnail, captions, and audience designation
- set Made for Kids accurately where applicable
- review copyright and reused/repetitious-content eligibility
- require a human approval state before public publishing

Do not store channel tokens in repository files.
