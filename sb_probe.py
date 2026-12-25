import sys, os
sys.path.insert(0,"/opt/data/quorum-ai/src")
from quorum.db.supabase import SupabaseClient

# init con pat del .env
import pathlib
env={}
for line in pathlib.Path("/opt/data/quorum-ai/.env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k,v=line.split("=",1); env[k.strip()]=v.strip()

sb=SupabaseClient(pat=env.get("SUPABASE_PAT"), project_ref=env.get("SUPABASE_PROJECT_REF"))
# quitar comillas raras
sb.pat=sb.pat.strip().strip("'\"") if sb.pat else sb.pat
sb.project_ref=sb.project_ref.strip().strip("'\"") if sb.project_ref else sb.project_ref

try:
    r=sb.execute_sql("SELECT vs.id, vs.asunto, vs.fecha, vs.aprobado FROM voting_sessions vs ORDER BY vs.fecha DESC LIMIT 5;")
    print("OK voting_sessions:", len(r))
    for row in r:
        print("  -", str(row.get("asunto"))[:70], "|", row.get("fecha"))
except Exception as e:
    print("ERR voting:", str(e)[:200])

try:
    r=sb.execute_sql("SELECT count(*) as c FROM individual_votes;")
    print("individual_votes count:", r)
except Exception as e:
    print("ERR votos:", str(e)[:200])

try:
    r=sb.execute_sql("SELECT count(*) as c FROM legislators;")
    print("legislators count:", r)
except Exception as e:
    print("ERR legs:", str(e)[:200])