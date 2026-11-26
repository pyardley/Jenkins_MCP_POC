FROM python:3.12-slim-bookworm

RUN pip install --no-cache-dir pytest==8.3.4
COPY run_modes.py /usr/local/bin/run_modes.py
ENTRYPOINT ["python", "-u", "/usr/local/bin/run_modes.py"]
