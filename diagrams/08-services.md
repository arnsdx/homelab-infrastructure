# 08 · Зависимости инфраструктурных сервисов

[Все схемы](README.md) · [Подробное описание](../services/README.md)

```mermaid
flowchart LR
  P["PVE"] -->|Вход через AD| AD["Каталог и DNS"]
  P -->|Образы по CIFS| AP["OpenWrt"]
  AD -->|Пересылка DNS| E["EDGE"]
  N["Monitor nginx"] -->|FastCGI| PHP["PHP-FPM"]
  Z["Zabbix Server"] --- PG["Локальный PostgreSQL"]
  G["GitLab CE"] --- DB["Встроенные PostgreSQL и Redis"]
  G --- W["Workhorse и nginx"]
  RN["ВМ с меткой Runner"] -.->|Регистрация не проверена| G
  DO["Docker Engine"] --- CO["Два проекта Compose"]
```

Каждая группа показывает отдельную зависимость. Пунктиром отмечена неподтверждённая регистрация Runner. Схема не предполагает общего обратного прокси или успешного выполнения заданий CI.
