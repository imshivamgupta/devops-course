# ---- Base image -------------------------------------------------------------
# Start FROM an official Python image. "-slim" is a stripped-down Debian: much
# smaller than the default (~150MB vs ~1GB), so it pulls and deploys faster and
# has fewer packages that could contain vulnerabilities. We pin 3.13 to match
# the Python you run locally — same principle as pinning dependencies.
FROM python:3.13-slim

# ---- Working directory ------------------------------------------------------
# All following commands run relative to /app inside the image's filesystem.
WORKDIR /app

# ---- Dependencies FIRST (this ordering is the key Docker lesson) ------------
# Each instruction becomes a cached "layer". Docker reuses a layer if its
# inputs haven't changed. Your code changes constantly; your dependencies
# rarely do. By copying ONLY requirements.txt and installing before copying the
# code, the slow "pip install" layer is cached and reused on every rebuild
# where requirements.txt is unchanged — turning minute-long rebuilds into
# seconds. Note: only requirements.txt (runtime), NOT requirements-dev.txt —
# pytest has no business in a production image.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- Now the application code ----------------------------------------------
# Copied after deps so editing app.py doesn't invalidate the pip-install layer.
COPY . .

# ---- Run as a non-root user (security best practice) ------------------------
# If the app is ever compromised, the attacker is a limited user, not root.
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

# ---- Document the port ------------------------------------------------------
# EXPOSE is documentation; the actual port mapping happens at "docker run -p".
EXPOSE 5000

# ---- Container health --------------------------------------------------------
# Docker (and later Kubernetes) will poll this to know the app is truly alive.
# We use Python for the check because the slim image has no curl installed.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# ---- Start command ----------------------------------------------------------
# Use gunicorn, NOT `python app.py`. Flask's built-in server prints a big
# "do not use in production" warning — it's single-threaded and not hardened.
# gunicorn is a real production WSGI server. "app:app" = the `app` object in app.py.
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
