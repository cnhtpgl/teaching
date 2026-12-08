# Mathematics — Teaching Resources

Website: https://cnhtpgl.github.io/teaching/

This site is generated automatically from the PDFs in `materials/`. It uses plain HTML and CSS, with no JavaScript or Python packages.

## One-time upgrade (existing repository)

1. Unzip the upgrade. In GitHub Desktop select the teaching repository, then Repository → Show in Finder.
2. Copy `generate.py`, `courses.json`, `README.md`, `.gitignore`, and the `templates` folder into the repository root. Copy `assets/style.css` into the existing `assets` folder (replace the old stylesheet). Copy the `.github` folder into the repository root. In Finder use Command+Shift+. to reveal hidden files. If `.github` already exists, copy only `workflows/deploy.yml` into it, preserving other files. If `.gitignore` already exists, append the new rules instead of replacing it.
3. Leave `materials` alone. Remove the old root `index.html` and the three old HTML files under `courses/` (they are obsolete; the generator recreates their published URLs). Do not remove PDFs or other unrelated files. The old Pages site may briefly be unavailable during the source switch.
4. In https://github.com/cnhtpgl/teaching/settings/pages set Source to **GitHub Actions**. Do not select or create one of GitHub's suggested workflow templates; this package already contains one.
5. In GitHub Desktop commit the changes (e.g. “Automate teaching website”) and Push origin.
6. Check https://github.com/cnhtpgl/teaching/actions for the workflow named “Build and deploy teaching website”. If needed, open it and select Run workflow → main → Run workflow. Verify the live website and a PDF link after the run succeeds. If the workflow is absent, make sure `.github/workflows/deploy.yml` was copied and pushed.

## Add or remove materials

Copy PDFs into the matching course folder using Finder. The title of a PDF link is its filename without `.pdf`. Folder names become headings. Direct PDFs in a course folder appear under General Materials; PDFs directly in a chapter folder appear immediately below that chapter heading. Subfolders become section headings. Empty folders and non-PDF files are ignored. Chapter and section numbers sort naturally; General headings go first and Assessment headings go last. Ordinary links open in the same tab (students can choose a new tab).

Example (make these folders yourself; no sample PDF is included):

```
materials/
  ma261/
    General Materials/
      Integration Techniques Review.pdf
    Chapter 15 - Multiple Integrals/
      15.1 - Double Integrals over Rectangles/
        Lecture Notes.pdf
        Revision Sheet.pdf
      15.3 - Double Integrals in Polar Coordinates/
        Lecture Notes.pdf
        Revision Sheet.pdf
    Assessment Preparation/
      Final Exam Review.pdf
```

Commit and push in GitHub Desktop. GitHub builds and deploys the new site automatically. To replace a PDF, use the same filename. To remove a resource, delete the PDF and commit/push. Public repository history may retain deleted files, so never commit confidential material.

## Change design or add courses

- `assets/style.css`: typography, colours, spacing.
- `templates/page.html`: shared page shell and footer.
- `generate.py`: homepage text and page structure.
- `courses.json`: course IDs and titles. To add a course, add an entry (unique lowercase ID) and create a matching folder under `materials/`. The homepage and course page are generated automatically.

## Optional local preview

With Python 3.8 or newer installed, open Terminal in the repository folder and run `python3 generate.py`. Double-click `_site/index.html` in Finder (show hidden files if needed). The generated `_site` is ignored by Git; do not commit or edit it. GitHub runs the generator for you, so local Python is not needed for routine uploads.

Only generated HTML, CSS and discovered PDFs in the configured course folders are included in the deployed site. All files committed to the public repository itself remain public, including history. Do not commit private exams, student data or material you do not have permission to share.
