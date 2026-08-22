# DevOps hands-on course

A single small web app taken all the way down a real DevOps pipeline.
Each module adds one layer.

## Modules
1. **Sample app + Git** ← you are here
2. Containerize with Docker
3. Multi-container with Docker Compose
4. CI pipeline (build + test)
5. CD (build, push, deploy)
6. Kubernetes deployment

## Run it locally (Module 1)
```bash
python3 -m venv .venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

pytest -v                         # run the tests
python app.py                     # start the server on http://localhost:5000
```

Then in another terminal:
```bash
curl http://localhost:5000/       # {"message":"Hello, DevOps!"}
curl http://localhost:5000/health # {"status":"ok"}
```

## Containerize it (Module 2)
Requires Docker Desktop installed and running.
```powershell
docker build -t hello-devops:1.0 .        # build the image
docker images                             # see it + its size
docker run -d -p 5000:5000 --name hello hello-devops:1.0
# visit http://localhost:5000/health  (or: curl.exe http://localhost:5000/health)
docker ps                                 # STATUS shows "(healthy)" once the healthcheck passes
docker logs hello                         # see gunicorn's startup output
docker stop hello; docker rm hello        # clean up
```

## Multi-container with Compose (Module 3)
```powershell
docker compose up --build          # builds web, pulls redis, starts both
# hit http://localhost:5000/count a few times — it increments (stored in Redis)
docker compose ps
docker compose logs -f web
docker compose down                # stop & remove both containers + the network
```

## CI pipeline (Module 4)
Push to GitHub; the workflow in `.github/workflows/ci.yml` runs automatically.
```bash
git add .
git commit -m "Add CI pipeline"
git remote add origin https://github.com/<your-username>/devops-course.git  # first time only
git push -u origin main
```
Watch it under the repo's **Actions** tab. Green check = tests passed and image builds.

## CD — build, push, deploy (Module 5)
On every push to `main`, the pipeline now also builds the image, pushes it to
GitHub Container Registry, and runs a (placeholder) deploy.
```bash
git add . && git commit -m "Module 5: add CD (push + deploy)"
git push
```
Then on GitHub:
- **Actions** tab → watch `test` → `build-and-push` → `deploy`.
- Repo home → **Packages** → your image appears, tagged `latest` and `sha-<commit>`.
- Optional: Settings → **Environments** → `production` → add yourself as a
  *required reviewer* to see the deploy job pause for manual approval.
