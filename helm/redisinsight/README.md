Example install for heywood8/redisinsight:

```bash
helm repo add heywood8 https://heywood8.github.io/helm-charts/
helm upgrade --install redisinsight heywood8/redisinsight -n redisinsight --create-namespace   -f helm/redisinsight/values.yaml   -f helm/redisinsight/values.local.yaml
kubectl apply -f helm/redisinsight/pvc.yaml
kubectl apply -f helm/redisinsight/ingress.yaml
```
