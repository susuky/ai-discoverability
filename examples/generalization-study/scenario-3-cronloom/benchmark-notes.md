# CronLoom Parser Edge-Case Notes

Tested against 50 standard 5-field Vixie cron schedules locally in-browser:
- Weekday ranges (`1-5`) map to systemd `Mon..Fri`.
- Step values (`*/10`) map to `*:0/10`.
- Non-standard `@reboot` macros are flagged as requiring `OnBootSec=` rather than `OnCalendar=`.
