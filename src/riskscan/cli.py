import typer

app = typer.Typer(help="LLM-assisted vulnerability and EOL triage.")


@app.command()
def scan(path: str = typer.Argument(None, help="Input file")) -> None:
    """Scan a dependency file (placeholder)."""
    typer.echo(f"riskscan: not implemented yet ({path})")


if __name__ == "__main__":
    app()
