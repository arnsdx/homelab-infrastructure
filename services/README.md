# Linux и прикладные сервисы

[Зависимости](../diagrams/08-services.md) · [Реестр](../inventory/README.md)

| ВМ | Платформа | Подтверждённые компоненты |
|---|---|---|
| Monitor | Debian 13 | Zabbix Server, nginx, PHP-FPM, SNMP, PostgreSQL, Bridge Adapter |
| Containers | Debian 13 | Docker CE, containerd, overlayfs, два проекта Compose и два работающих контейнера |
| GitLab | Ubuntu 24.04 LTS | GitLab CE, Gitaly, Workhorse, nginx, PostgreSQL и Redis |
| Linux lab и Jump | Debian 13 | SSH, cron, QEMU Guest Agent и корневые системы ext4 |
| Runner | Debian 13 | Версия ОС через Guest Agent. Регистрация исполнителя CI не проверялась |

## Размещение приложений и данных

На Monitor каталог PostgreSQL находится на отдельном разделе. У GitLab отдельный диск смонтирован в `/opt/gitlab`, тогда как `/var/opt/gitlab` относится к корневой системе. Число дисков не показывает, где хранятся изменяемые данные. Перед восстановлением нужно проверить реальные пути приложений.

На контейнерном узле используются Compose и службы systemd для проектов. На проверенных по SSH гостях видны таймеры APT, очистки дисков и ротации журналов. Расписание и результат последнего запуска проверяются отдельно.
