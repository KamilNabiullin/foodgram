{{- define "foodgram.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.fullname" -}}
{{- if .Values.fullnameOverride -}}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" -}}
{{- else -}}
{{- printf "%s-%s" .Release.Name (include "foodgram.name" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
{{- end -}}

{{- define "foodgram.namespace" -}}
{{- default .Release.Namespace .Values.namespace.name -}}
{{- end -}}

{{- define "foodgram.labels" -}}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" }}
app.kubernetes.io/name: {{ include "foodgram.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
app: {{ .Values.commonLabels.app }}
{{- end -}}

{{- define "foodgram.selectorLabels" -}}
app.kubernetes.io/name: {{ include "foodgram.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
app: {{ .Values.commonLabels.app }}
{{- end -}}

{{- define "foodgram.componentLabels" -}}
{{ include "foodgram.selectorLabels" . }}
component: {{ .component }}
{{- end -}}

{{- define "foodgram.frontendFullname" -}}
{{- printf "%s-frontend" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.backendFullname" -}}
{{- printf "%s-backend" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.workerFullname" -}}
{{- printf "%s-celery-worker" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.flowerFullname" -}}
{{- printf "%s-flower" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.nginxFullname" -}}
{{- printf "%s-nginx" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.backendConfigmapName" -}}
{{- printf "%s-backend-config" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.dbConfigmapName" -}}
{{- printf "%s-db-config" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.nginxConfigmapName" -}}
{{- printf "%s-nginx-config" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "foodgram.secretName" -}}
{{- if .Values.secrets.existingSecret -}}
{{- .Values.secrets.existingSecret -}}
{{- else -}}
{{- printf "%s-secret" (include "foodgram.fullname" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
{{- end -}}

{{- define "foodgram.postgresServiceName" -}}
{{- if .Values.postgres.fullnameOverride -}}
{{- .Values.postgres.fullnameOverride -}}
{{- else -}}
{{- printf "%s-%s" .Release.Name (default "postgres" .Values.postgres.nameOverride) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
{{- end -}}

{{- define "foodgram.envFrom" -}}
- configMapRef:
    name: {{ include "foodgram.backendConfigmapName" . }}
- configMapRef:
    name: {{ include "foodgram.dbConfigmapName" . }}
- configMapRef:
    name: {{ include "foodgram.fullname" . }}-redis-config
- secretRef:
    name: {{ include "foodgram.secretName" . }}
{{- range .Values.backend.envFromSecrets }}
- secretRef:
    name: {{ . }}
{{- end }}
{{- end -}}

{{- define "foodgram.sharedEnv" -}}
- name: DB_NAME
  valueFrom:
    secretKeyRef:
      name: {{ include "foodgram.secretName" . }}
      key: POSTGRES_DB
- name: RABBITMQ_HOST
  value: {{ .Values.rabbitmq.host | quote }}
- name: RABBITMQ_PORT
  value: {{ .Values.rabbitmq.port | quote }}
- name: RABBITMQ_VHOST
  value: {{ .Values.rabbitmq.vhost | quote }}
- name: RABBITMQ_EXCHANGE
  value: {{ .Values.rabbitmq.exchange | quote }}
- name: CELERY_RESULT_BACKEND
  value: {{ .Values.celery.resultBackend | quote }}
- name: REDIS_PASSWORD
  valueFrom:
    secretKeyRef:
      name: {{ include "foodgram.secretName" . }}
      key: REDIS_PASSWORD
{{- if .Values.celery.brokerUrl }}
- name: CELERY_BROKER_URL
  value: {{ .Values.celery.brokerUrl | quote }}
{{- end }}
{{- range .Values.backend.env }}
- name: {{ .name }}
  value: {{ .value | quote }}
{{- end }}
{{- end -}}
