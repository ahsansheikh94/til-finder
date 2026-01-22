"""CLI interface for TIL Finder."""

import click
import pyperclip
from typing import Optional
from .storage import TILStorage
from .search import FuzzySearcher


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """TIL Finder - Fast CLI tool for managing and searching your Today I Learned snippets."""
    pass


@cli.command()
@click.argument('title')
@click.argument('content')
def add(title: str, content: str):
    """Add a new TIL entry.
    
    Example:
        til add "Docker Prune" "docker system prune -a --volumes"
    """
    storage = TILStorage()
    entry = storage.add(title, content)
    
    click.echo(click.style("✓ TIL added successfully!", fg="green"))
    click.echo(f"  ID: {entry['id']}")
    click.echo(f"  Title: {entry['title']}")


@cli.command()
@click.argument('query')
@click.option('--limit', '-n', default=10, help='Maximum number of results to show')
@click.option('--min-score', '-s', default=50, help='Minimum similarity score (0-100)')
def find(query: str, limit: int, min_score: int):
    """Search for TIL entries using fuzzy matching.
    
    Example:
        til find "docker prune"
        til find "dkr prn"  # Fuzzy matching works!
    """
    storage = TILStorage()
    entries = storage.get_all()
    
    if not entries:
        click.echo(click.style("No TIL entries found. Add one with: til add \"Title\" \"Content\"", fg="yellow"))
        return
    
    searcher = FuzzySearcher(entries)
    results = searcher.search(query, limit=limit, min_score=min_score)
    
    if not results:
        click.echo(click.style(f"No matches found for '{query}'", fg="red"))
        return
    
    click.echo(click.style(f"\nFound {len(results)} result(s):\n", fg="cyan", bold=True))
    
    for i, entry in enumerate(results, 1):
        score = entry.get("_score", 0)
        click.echo(click.style(f"[{i}] {entry['title']}", fg="green", bold=True))
        click.echo(click.style(f"    Score: {score}%", fg="blue", dim=True))
        click.echo(f"    {entry['content']}")
        click.echo()


@cli.command()
@click.argument('query')
@click.option('--min-score', '-s', default=50, help='Minimum similarity score (0-100)')
def clip(query: str, min_score: int):
    """Find a TIL entry and copy it to clipboard.
    
    Example:
        til clip "docker prune"
    """
    storage = TILStorage()
    entries = storage.get_all()
    
    if not entries:
        click.echo(click.style("No TIL entries found. Add one with: til add \"Title\" \"Content\"", fg="yellow"))
        return
    
    searcher = FuzzySearcher(entries)
    result = searcher.find_best_match(query, min_score=min_score)
    
    if not result:
        click.echo(click.style(f"No match found for '{query}'", fg="red"))
        return
    
    # Copy content to clipboard
    try:
        pyperclip.copy(result['content'])
        click.echo(click.style(f"✓ Copied to clipboard:", fg="green"))
        click.echo(click.style(f"  {result['title']}", fg="cyan", bold=True))
        click.echo(f"  {result['content']}")
    except Exception as e:
        click.echo(click.style(f"Error copying to clipboard: {e}", fg="red"))


@cli.command()
def list():
    """List all TIL entries."""
    storage = TILStorage()
    entries = storage.get_all()
    
    if not entries:
        click.echo(click.style("No TIL entries found.", fg="yellow"))
        return
    
    click.echo(click.style(f"\nTotal TIL entries: {len(entries)}\n", fg="cyan", bold=True))
    
    for entry in entries:
        click.echo(click.style(f"[{entry['id']}] {entry['title']}", fg="green", bold=True))
        click.echo(f"    {entry['content'][:80]}{'...' if len(entry['content']) > 80 else ''}")
        click.echo()


if __name__ == '__main__':
    cli()
