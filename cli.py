import click
from db import get_conn

@click.group()
def cli():
    pass

@cli.command()
@click.argument("titre")
def add_course(titre):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO COURS (titre, credits) VALUES (%s, %s)",
        (titre, 3)
    )
    conn.commit()
    conn.close()
    click.echo(f"تمت إضافة المقرر: {titre}")

if __name__ == "__main__":
    cli()
python cli.py add-course "Programmation Python"
