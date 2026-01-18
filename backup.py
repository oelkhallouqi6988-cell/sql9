import subprocess
import datetime

date = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_universite_{date}.sql"

subprocess.run([
    "mysqldump", "-u", "root", "-pVotreMdp",
    "--routines", "--triggers", "universite",
    "-r", filename
])
print("La sauvegarde a été créée avec succès")

CREATE USER 'appuser'@'localhost' IDENTIFIED BY 'app_pwd';
GRANT SELECT, INSERT, UPDATE, DELETE ON universite.* TO 'appuser'@'localhost';
