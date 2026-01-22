# TIL Finder

A fast CLI tool for managing and searching your "Today I Learned" snippets. Perfect for senior engineers who have snippets, SQL queries, or complex regex patterns scattered across different tools.

## Features

- 🚀 **Fast fuzzy search** - Find entries even with typos or partial matches (e.g., `dkr prn` finds `Docker Prune`)
- 📋 **Clipboard integration** - Instantly copy snippets to your clipboard
- 💾 **Local storage** - All data stored in `~/.config/til-finder/til.json`
- 🎯 **Simple commands** - Intuitive CLI interface

## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install the package (optional, for global `til` command):
```bash
pip install -e .
```

Alternatively, you can run it directly:
```bash
python -m til_finder.cli
```

## Usage

### Add a new TIL entry

```bash
til add "Docker Prune" "docker system prune -a --volumes"
til add "Git Squash" "git rebase -i HEAD~3"
til add "Regex Email" "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
```

### Search for entries

```bash
til find "docker prune"
til find "dkr prn"  # Fuzzy matching works!
til find "git"
```

Options:
- `--limit, -n`: Maximum number of results (default: 10)
- `--min-score, -s`: Minimum similarity score 0-100 (default: 50)

### Copy to clipboard

```bash
til clip "docker prune"
```

This finds the best match and automatically copies the content to your clipboard.

### List all entries

```bash
til list
```

## Examples

```bash
# Add some common snippets
til add "Docker Cleanup" "docker system prune -a --volumes --force"
til add "Kubernetes Pod Logs" "kubectl logs -f <pod-name> -n <namespace>"
til add "PostgreSQL Backup" "pg_dump -U username -d dbname > backup.sql"

# Search with fuzzy matching
til find "docker"        # Finds "Docker Cleanup"
til find "k8s logs"      # Finds "Kubernetes Pod Logs"
til find "pg backup"     # Finds "PostgreSQL Backup"

# Quick clipboard copy
til clip "docker"        # Copies Docker Cleanup command
```

## Storage

All TIL entries are stored in `~/.config/til-finder/til.json`. You can:
- Manually edit the JSON file if needed
- Backup the directory to sync across machines
- Version control it (though be careful with sensitive data)

## Future Enhancements

- GitHub Gist integration for cloud sync
- Markdown file support
- Tagging system
- Edit and delete commands
- Export/import functionality

## License

MIT
