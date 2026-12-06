# IXIA Desk on hostd1 (since 5 Dec 2026)

The Vultr VMs (desk 155.138.147.8, portal 155.138.147.52) were retired on 5 Dec 2026 after the
hackathon credit ran out. Desk and the demo portal now run together on our server hostd1
(173.212.212.40, `ssh root@173.212.212.40`, Ubuntu 24.04, aaPanel nginx).

| Piece | Where |
|---|---|
| Code (copy of the Vultr desk VM working tree, incl. node_modules) | `/opt/ixia-desk` |
| Node 20 (private, the system has none) | `/opt/ixia-runtime/node20` |
| Desk controller | `ixia-desk.service` → 127.0.0.1:8080, env `/etc/ixia-desk/desk.env`, data `/var/lib/ixia-desk` |
| Demo portal | `rc-portal.service` (user `rcportal`) → :8090, env `/etc/rc-portal/portal.env`, data `/var/lib/rc-portal/portal-data.json` |
| Sandbox | docker.io, network `desk-sbx` (internal), container `desk-proxy` (allow portal-demo.ixia.online), image `ixia-desk-sandbox:dev` |
| Web | `/www/server/panel/vhost/nginx/ixia-desk.conf` (copy here: `nginx-ixia-desk.conf`); portal `/admin/` only from hostd1 itself |
| TLS | certbot lineage `desk.ixia.online` (desk + portal-demo), webroot `/var/www/certbot-ixia`, deploy hook reloads nginx |
| DNS | Cloudflare zone ixia.online, A `desk` and `portal-demo` → 173.212.212.40, not proxied, TTL 120 |

Recreate the proxy after a docker reset: `PORTAL_HOST=portal-demo.ixia.online bash deploy/desk-up.sh`
from `/opt/ixia-desk` (with `/opt/ixia-runtime/node20/bin` not needed: the proxy runs in node:20-alpine).

Backups taken before the move (firewall rules, nginx vhosts): `/root/backup-ixia-desk-1205/` on hostd1.
Full copies of both Vultr VMs: `/data/backups/ixia-desk-agent/vultr-final-1205/` on the workstation.

Models still come from Vultr Serverless Inference (`VULTR_INFERENCE_KEY` in desk.env): every demo run
is billed to the Vultr account.
