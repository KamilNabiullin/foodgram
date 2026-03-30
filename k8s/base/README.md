# Kubernetes base manifests for Foodgram

This directory contains Kubernetes manifests for the educational Foodgram setup in Minikube.

Resources:

- `namespace.yaml` creates namespace `foodgram`.
- `frontend-deployment.yaml` and `frontend-service.yaml` run and expose frontend.
- `backend-deployment.yaml`, `backend-service.yaml`, and `backend-configmap.yaml` run backend and provide app configuration.
- `db-secret.yaml` and `db-configmap.yaml` store PostgreSQL credentials and port configuration.
- `postgres-pv.yaml`, `postgres-pvc.yaml`, `postgres-service.yaml`, and `postgres-statefulset.yaml` deploy PostgreSQL with persistent storage.
- `nginx-configmap.yaml`, `nginx-deployment.yaml`, and `nginx-service.yaml` run Nginx as the internal router.
- `migrate-job.yaml` runs Django migrations.
- `django-cronjob.yaml` runs `python manage.py clearsessions` every 6 hours.
- `ingress.yaml` exposes the application via Ingress for `foodgram.local`.
- `tls-secret.yaml` contains a placeholder TLS secret for HTTPS.

Apply order:

```bash
kubectl apply -f k8s/base/namespace.yaml
kubectl apply -f k8s/base/
```

Checks:

```bash
kubectl get all -n foodgram
kubectl get pvc,pv -n foodgram
kubectl get ingress -n foodgram
kubectl get configmap,secret -n foodgram
kubectl logs job/django-migrate -n foodgram
```

Local host for Minikube:

```text
foodgram.local
```

Add this host to your local hosts file and point it to the Minikube IP.
