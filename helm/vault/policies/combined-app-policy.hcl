path "secret/data/foodgram/app" {
  capabilities = ["read", "list"]
}

path "secret/data/foodgram/db" {
  capabilities = ["read", "list"]
}

path "secret/data/foodgram/rabbitmq" {
  capabilities = ["read", "list"]
}

path "secret/data/foodgram/redis" {
  capabilities = ["read", "list"]
}

path "secret/metadata/foodgram/*" {
  capabilities = ["read", "list"]
}
