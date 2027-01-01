"""Check the profile's public Markdown and project-proof link structure.

This intentionally validates syntax, repository correspondence, and live-site
anchor structure without fetching external pages or using account credentials.
The actual CI results and destination content still require human review.
"""
from pathlib import Path
from urllib.parse import urlsplit
import re

OWNER = 'Mamanthkondapalli'
SITE = 'mamanthkondapalli.github.io'
PROJECTS = {
    'rag-release-gate': 'release-lab',
    'rag-document-chatbot': 'project-rag',
    'skin-analysis-app': 'project-skin',
    'inventory-forecasting-optimization': 'project-inventory',
    'healthcare-risk-platform': 'project-health',
}
LINK = re.compile(r'\[([^\]\n]+)\]\(([^)\s]+)\)')


def validate(source):
    assert source.startswith('# Mamanth Kondapalli\n'), 'Missing profile name'
    assert '**Forward Deployed Engineer |' in source, 'Missing headline'
    for heading in ['Selected projects', 'Experience', 'Technical focus', 'Education']:
        assert source.count('\n## '+heading+'\n') == 1, heading
    # These are current verified résumé facts; deliberate résumé changes
    # should update the corresponding assertions along with the README.
    for fact in [
        '**Forward Deployed Engineer, Scale AI** · September 2025–Present · USA',
        '**AI Engineer, Kanerika** · February 2022–June 2024 · India',
        'MEng in Computer Science — University of Cincinnati, May 2026',
        'BTech in Computer Science — CVR College of Engineering, May 2024',
    ]:
        assert fact in source, 'Missing verified identity or date: '+fact
    matches = LINK.findall(source)
    assert len(matches) == source.count(']('), 'Malformed Markdown link'
    destinations = []
    for label, destination in matches:
        link = urlsplit(destination)
        assert label.strip() and link.scheme == 'https' and link.hostname in {'github.com', SITE}, destination
        assert link.username is None and link.password is None and link.port is None, destination
        assert not link.query and not re.search(r'[<>\[\]{}]', destination), destination
        if link.hostname == 'github.com':
            parts = link.path.strip('/').split('/')
            assert len(parts) >= 2 and parts[0].casefold() == OWNER.casefold(), destination
        else:
            assert link.path == '/', destination
        destinations.append(destination)
    assert len(destinations) == len(set(destinations)), 'Duplicate link destination'
    assert 'https://'+SITE+'/' in destinations, 'Missing homepage link'
    for repo, anchor in PROJECTS.items():
        base = f'https://github.com/{OWNER}/{repo}'
        linked = [line for line in source.splitlines() if f']({base})' in line]
        assert len(linked) == 1, f'Missing or duplicate project: {repo}'
        links = [url for _, url in LINK.findall(linked[0])]
        assert any(re.fullmatch(re.escape(base)+r'/actions/runs/[1-9][0-9]*', url) for url in links), f'Missing matching CI proof: {repo}'
        assert f'https://{SITE}/#{anchor}' in links, f'Missing portfolio project jump: {repo}'
    print('Profile sections, résumé facts, and matching project proof link structure PASS')


if __name__ == '__main__':
    validate((Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8'))
