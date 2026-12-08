# Mathematics Course Resources

Plain HTML and CSS; no JavaScript, dependencies, build step or account credentials. All URLs are relative, so the site also works as a project site or when opened locally.

## Preview
Unzip the archive and open `index.html` in a browser. Course pages are linked in the navigation. No PDFs are included. Topics are illustrative and can be changed to match your actual syllabus.

## Publish on GitHub Pages
1. Sign in at https://github.com/ and create a public repository named `YOUR-USERNAME.github.io` (replace YOUR-USERNAME with your actual GitHub username in lowercase). If that user site already exists, use a repository such as `teaching` instead.
2. Upload the **contents** of this directory to the repository root, preserving the `assets`, `courses` and `materials` directories. Do not upload the ZIP as a single file. GitHub Desktop is convenient for preserving folders; the web interface also supports uploads. `.nojekyll` disables Jekyll processing; if your file manager hides it, create an empty file named `.nojekyll` in the repository using GitHub's web editor.
3. Commit the files to `main`.
4. In the repository, open Settings → Pages. Under Build and deployment, select Deploy from a branch, then main and / (root), then Save.
5. When deployment completes, the Pages settings show the live URL (typically `https://YOUR-USERNAME.github.io/`, or `https://YOUR-USERNAME.github.io/teaching/` for the project repository).

Official guide: https://docs.github.com/en/pages/quickstart

## Add a PDF
Example: upload `15.3-revision.pdf` into `materials/ma261/`. Open `courses/ma261.html`, find section 15.3, remove its “No materials posted yet” paragraph, and add the following inside that section:

```html
<ul class="resources">
  <li><a class="pdf" href="../materials/ma261/15.3-revision.pdf">Revision Sheet</a></li>
</ul>
```

Add more `<li>` entries for lecture notes, problems or solutions. Each empty section already has a commented-out example. File names are case-sensitive. Use simple filenames with hyphens and no spaces. Commit changes to publish updates. PDFs open in the current tab using the browser's PDF viewer where supported.

## Maintenance
Edit `index.html` to change the homepage; `assets/style.css` controls all page styling. Each course page is a standalone HTML file. Duplicate a section block to add a topic. To add an entire course, duplicate a course page and add its links to the homepage and navigation on all pages.

## Public access and storage
GitHub Pages is public; a free Pages repository is public too. Never upload grades, unpublished exams, confidential solutions, or unauthorised textbook scans. Removing a link does not restrict access, and deleting a file does not necessarily remove earlier Git history. Use Moodle or restricted storage for private materials. Browser uploads are limited to 25 MiB per file; the published Pages site must be no larger than 1 GB. Use approved external storage for oversized PDFs if needed.
