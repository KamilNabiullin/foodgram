# RabbitMQ values for Bitnami chart

Example install:

```bash
helm repo add bitnami https://charts.bitnami.com/bitnami
helm upgrade --install rabbitmq bitnami/rabbitmq -n rabbitmq --create-namespace \
  -f helm/rabbitmq/values.yaml \
  -f helm/rabbitmq/values.local.yaml
kubectl apply -f helm/rabbitmq/ingress.yaml
```

If Bitnami chart is unavailable in a local training environment, a Cloud Pirates mirror can be used as a fallback manually.
