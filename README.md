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
