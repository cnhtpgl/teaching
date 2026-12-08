"""Generate ordinary HTML pages from the PDF folders. No dependencies.
Run: python3 generate.py (output: _site/)
"""
from pathlib import Path
from html import escape
from string import Template
from urllib.parse import quote
import json
import re
import shutil

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_site'
MATERIALS = ROOT / 'materials'
TEMPLATE = Template((ROOT / 'templates/page.html').read_text(encoding='utf-8'))


def visible(p):
    return not p.name.startswith('.') and not p.is_symlink()


def natural(name):
    """Sort Chapter 2 before Chapter 10, and 15.2 before 15.10."""
    return tuple((1, int(x)) if x.isdigit() else (0, x.casefold())
                 for x in re.split(r'(\d+)', name))


def folder_order(p):
    name = p.name.casefold()
    if name.startswith('general'):
        rank = 0
    elif name.startswith(('assessment', 'exam', 'revision for exams')):
        rank = 2
    else:
        rank = 1
    return rank, natural(p.name), p.name


def pdf_order(p):
    name = p.stem.casefold()
    rank = next((i for i, prefix in enumerate(('lecture notes', 'handout', 'practice problems', 'revision', 'solutions'))
                 if name.startswith(prefix)), 5)
    return rank, natural(p.name), p.name


def pdfs(folder):
    return sorted((p for p in folder.iterdir() if visible(p) and p.is_file()
                   and p.suffix.lower() == '.pdf'), key=pdf_order)


def subfolders(folder):
    return sorted((p for p in folder.iterdir() if visible(p) and p.is_dir()), key=folder_order)


def resource_links(files):
    links = []
    for file in files:
        rel = file.relative_to(ROOT)
        destination = OUT / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, destination)
        href = '../' + quote(rel.as_posix(), safe='/')
        links.append(f'<a href="{escape(href, quote=True)}">{escape(file.stem)}</a>')
    return '<p class="resources">' + ' <span class="separator">·</span> '.join(links) + '</p>' if links else ''


def render_folder(folder, parents=(), depth=0):
    """Use h2 for chapters; h3 for sections (including deeper folder paths)."""
    files = resource_links(pdfs(folder))
    children = [render_folder(child, parents + (folder.name,), depth+1)
                for child in subfolders(folder)]
    children = [c for c in children if c]
    if not files and not children:
        return ''
    # For deeper levels, retain the section path for clarity.
    name = ' / '.join((*parents[1:], folder.name)) if depth > 1 else folder.name
    heading = 'h2' if depth == 0 else 'h3'
    # A chapter containing only sections still needs its own heading.
    # Intermediate folders without files are represented by their children's paths.
    parts = [f'<{heading}>{escape(name)}</{heading}>'] if depth < 2 or files else []
    if files:
        parts.append(files)
    return '\n'.join(parts + children)


def page(path, title, body, stylesheet):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEMPLATE.substitute(title=escape(title), stylesheet=stylesheet,
                                         body=body), encoding='utf-8')


def main():
    courses = json.loads((ROOT / 'courses.json').read_text(encoding='utf-8'))
    ids = [c['id'] for c in courses]
    if len(ids) != len(set(ids)) or any(not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', i) for i in ids):
        raise ValueError('Course IDs must be unique and contain only lowercase letters, digits, hyphens or underscores.')
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / 'assets').mkdir()
    shutil.copy2(ROOT / 'assets/style.css', OUT / 'assets/style.css')
    home = ['<header>', '<h1>Can Hatipoğlu</h1>',
            '<p class="subtitle">Mathematics — Teaching Resources</p>', '</header>', '<hr>', '<main>',
            '<p>Supplementary course materials, lecture notes, practice problems and revision sheets.</p>',
            '<h2>Courses</h2>', '<ul>']
    for course in courses:
        slug, title = course['id'], course['title']
        home.append(f'<li><a href="courses/{slug}.html">{escape(title)}</a></li>')
        body = ['<nav><a href="../index.html">← All courses</a></nav>',
                f'<h1>{escape(title)}</h1>', '<hr>', '<main>']
        folder = MATERIALS / slug
        sections = []
        if folder.is_dir() and not folder.is_symlink():
            direct = resource_links(pdfs(folder))
            if direct:
                sections.append('<h2>General Materials</h2>\n' + direct)
            sections.extend(s for child in subfolders(folder) if (s := render_folder(child)))
        body.extend(sections or ['<p>No materials posted yet.</p>'])
        body.append('</main>')
        page(OUT / 'courses' / f'{slug}.html', title + ' | Can Hatipoğlu', '\n'.join(body), '../assets/style.css')
    home.extend(['</ul>', '</main>'])
    page(OUT / 'index.html', 'Can Hatipoğlu — Teaching Resources', '\n'.join(home), 'assets/style.css')
    (OUT / '.nojekyll').touch()
    print(f'Generated {len(courses)} course pages and {len(list(OUT.rglob("*.[pP][dD][fF]")))} PDF files in {OUT}')


if __name__ == '__main__':
    main()
