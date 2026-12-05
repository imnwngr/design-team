#!/usr/bin/env python3
"""Install the pinned upstream skills beside Design Team without replacing existing skills."""
import argparse
import pathlib
import re
import shutil
import subprocess
import tempfile

CATALOG = pathlib.Path(__file__).resolve().parent.parent / 'skills/design-team/references/catalog.md'
# One canonical skills directory per repository; '.' means the repository itself is a skill.
ROOTS = {
    'Nutlope/hallmark': 'skills',
    'Leonxlnx/taste-skill': 'skills',
    'nextlevelbuilder/ui-ux-pro-max-skill': '.claude/skills',
    'jakubkrehel/skills': 'skills',
    'pbakaus/impeccable': '.agents/skills',
    'miqdadbadjuber/anti-slop': 'skills',
    'erkamyaman/unslop-anything': 'skills',
    'greensock/gsap-skills': 'skills',
    'nateherkai/scroll-craft': 'plugins/nateherk-design/skills',
    'oso95/scroll-world': 'skills',
    'CloudAI-X/threejs-skills': 'skills',
    'img2threejs/img2threejs': '.',
    'cathrynlavery/diagram-design': 'skills',
}


def pins():
    links = re.findall(r'https://github\.com/([\w.-]+/[\w.-]+)/blob/([0-9a-f]{40})/[^)\s]*SKILL\.md\)', CATALOG.read_text(encoding='utf-8'))
    if len(links) != len(ROOTS) or len(dict(links)) != len(links) or set(dict(links)) != set(ROOTS):
        raise ValueError('Catalog and upstream installation sources do not match')
    return links


def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)


def install(destination, preview=False):
    sources = pins()
    if preview:
        print(f'Would install pinned upstream skills next to {destination}')
        for repo, sha in sources:
            print(f'  {repo} at {sha} ({ROOTS[repo]})')
        print('Existing skill directories will be skipped; names are discovered after download.')
        return
    parent = destination.parent
    parent.mkdir(parents=True, exist_ok=True)
    # Build the complete plan before touching any installed skill.
    with tempfile.TemporaryDirectory(prefix='design-team-upstreams-') as temp:
        temp = pathlib.Path(temp)
        plan = []
        seen = {destination.name.casefold()}
        for i, (repo, sha) in enumerate(sources):
            checkout = temp / str(i)
            run('git', 'init', '-q', str(checkout))
            run('git', '-C', str(checkout), 'remote', 'add', 'origin', f'https://github.com/{repo}.git')
            run('git', '-C', str(checkout), 'fetch', '-q', '--depth=1', 'origin', sha)
            run('git', '-C', str(checkout), 'checkout', '-q', '--detach', 'FETCH_HEAD')
            if subprocess.check_output(['git', '-C', str(checkout), 'rev-parse', 'HEAD'], text=True).strip() != sha:
                raise RuntimeError(f'Unexpected revision for {repo}')
            root = checkout / ROOTS[repo]
            dirs = [checkout] if ROOTS[repo] == '.' else sorted(p for p in root.iterdir() if p.is_dir() and (p / 'SKILL.md').is_file())
            if not dirs or any(not (p / 'SKILL.md').is_file() for p in dirs):
                raise RuntimeError(f'No skills found for {repo}')
            for source in dirs:
                name = repo.split('/')[1] if ROOTS[repo] == '.' else source.name
                if name.casefold() in seen:
                    raise RuntimeError(f'Duplicate upstream skill name: {name}')
                seen.add(name.casefold())
                plan.append((repo, sha, name, source))
        for repo, sha, name, source in plan:
            target = parent / name
            if target.exists() or target.is_symlink():
                print(f'Skipped {target}: already exists (version not checked)')
                continue
            # copytree refuses an existing destination, including one created concurrently.
            # A failed copy may leave a partial new directory for the user to inspect.
            shutil.copytree(source, target, ignore=shutil.ignore_patterns('.git'))
            print(f'Installed {name} from {repo} at {sha}')
    print('Upstream dependencies were not installed; consult each skill for prerequisites.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('destination', type=pathlib.Path)
    parser.add_argument('--preview', action='store_true')
    args = parser.parse_args()
    install(args.destination.resolve(), args.preview)
