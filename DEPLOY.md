# Deploying to Google Cloud Run

This document provides instructions for deploying the website to Google Cloud Run.

## Prerequisites

- A Google Cloud Platform (GCP) project.
- The `gcloud` command-line tool installed and configured.
- A Cloud SQL for PostgreSQL instance.

## 1. Build the Docker image

You can build the Docker image using Google Cloud Build. This will build the image and push it to Google Container Registry (GCR).

Run the following command from the root of the project:

```sh
gcloud builds submit --tag gcr.io/[PROJECT_ID]/corp-site
```

Replace `[PROJECT_ID]` with your GCP project ID.

## 2. Deploy to Cloud Run

Once the image is built, you can deploy it to Cloud Run.

```sh
gcloud run deploy corp-site \
    --image gcr.io/[PROJECT_ID]/corp-site \
    --platform managed \
    --region [REGION] \
    --allow-unauthenticated
```

Replace `[PROJECT_ID]` and `[REGION]` with your project ID and desired region.

## 3. Configure the database

You will need to set the `DATABASE_URL` environment variable on your Cloud Run service to connect to your Cloud SQL instance.

The format of the `DATABASE_URL` is:

```
postgres://[USER]:[PASSWORD]@[HOST]:[PORT]/[DB_NAME]
```

You can set the environment variable when deploying or by updating the service:

```sh
gcloud run services update corp-site \
    --update-env-vars DATABASE_URL="postgres://..."
```

**Note:** For connecting to Cloud SQL from Cloud Run, it is recommended to use a private IP and a VPC connector, or to use the Cloud SQL proxy. The `DATABASE_URL` might need to be adjusted based on your connection method. For the proxy, the host would typically be `/cloudsql/[CONNECTION_NAME]`.

## 4. Set other environment variables

You might want to set other environment variables, such as `DEBUG`:

```sh
gcloud run services update corp-site \
    --update-env-vars DEBUG="False"
```
