# Serve /predict. Build from the repo root:
#   docker build -f project/A5/Dockerfile -t queens-predict .
#   docker run --rm -p 8000:8000 \
#     -v "$PWD/project/data/processed/a5.sqlite:/srv/project/data/processed/a5.sqlite:ro" queens-predict
FROM python:3.14-slim

WORKDIR /srv
COPY project/A5/requirements.txt project/A5/requirements.txt
RUN pip install --no-cache-dir -r project/A5/requirements.txt

# Copied in: the code and the saved model, so the image always serves the model scored on the holdout.
# Mounted at run time, not copied: the imported data (a5.sqlite), so new data needs no rebuild.
COPY project/A4/features.py project/A4/features.py
COPY project/A4/model/ project/A4/model/
COPY project/A5/predict.py project/A5/import_data.py project/A5/
COPY project/A5/app/main.py project/A5/app/main.py
COPY project/A5/app/static/ project/A5/app/static/

EXPOSE 8000
CMD ["uvicorn", "main:app", "--app-dir", "project/A5/app", "--host", "0.0.0.0", "--port", "8000"]
