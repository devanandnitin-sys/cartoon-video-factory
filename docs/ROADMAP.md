# Roadmap

## Milestone 1 — Cloud control plane
- [x] Dashboard and job APIs
- [x] Persistent relational model (SQLite preview / PostgreSQL deployment)
- [x] Demo story provider
- [x] Container and Render Blueprint
- [ ] Verify first deployed instance and database connection

## Milestone 2 — Real content generation
- [ ] Select story LLM provider and implement adapter
- [ ] Define character bible and reusable reference assets
- [ ] Select video generation provider after price/quality test
- [ ] Generate scene clips and store originals in object storage
- [ ] Add retries, timeouts, concurrency controls, and per-job cost ledger

## Milestone 3 — Video assembly and review
- [ ] Cloud rendering worker for clip assembly, narration, music, and captions
- [ ] Vertical 1080x1920 output validation
- [ ] Audio loudness, duration, black-frame, and failed-render checks
- [ ] Human review and approval dashboard

## Milestone 4 — Scheduling and publishing
- [ ] Scheduler with Asia/Kolkata timezone
- [ ] Publishing integration only after channel authorization
- [ ] Private upload test and manual approval before public release
- [ ] Analytics and performance reporting

## Budget rule

Do not scale beyond one paid test until the measured end-to-end cost per accepted video is known. The ₹10k–₹20k monthly target may require short clips, reusable assets, limited retries, and constrained generation quality.
