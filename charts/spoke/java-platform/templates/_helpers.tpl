{{- define "java-platform.publicDomain" -}}
{{- $domain := .Values.global.localClusterDomain | default "apps.example.test" -}}
{{- if hasPrefix "apps." $domain -}}
{{- $domain = trimPrefix "apps." $domain -}}
{{- end -}}
public.{{ $domain }}
{{- end -}}
