import os
import shutil
import re

def build_github_pages():
    project_root = os.getcwd()
    frontend_dir = os.path.join(project_root, "frontend")
    docs_dir = os.path.join(project_root, "docs")

    if os.path.exists(docs_dir):
        shutil.rmtree(docs_dir)
    os.makedirs(docs_dir, exist_ok=True)

    # Copy css, js, assets
    for folder in ["css", "js", "assets"]:
        src = os.path.join(frontend_dir, folder)
        dst = os.path.join(docs_dir, folder)
        if os.path.exists(src):
            shutil.copytree(src, dst)

    # Read frontend/index.html and update static paths to relative
    with open(os.path.join(frontend_dir, "index.html"), "r", encoding="utf-8") as f:
        html_content = f.read()

    # Replace /static/ with ./
    html_content = html_content.replace('href="/static/', 'href="./')
    html_content = html_content.replace('src="/static/', 'src="./')

    with open(os.path.join(docs_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_content)

    # Also copy to root index.html if desired, or keep in docs
    with open(os.path.join(docs_dir, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    # Update docs/js/app.js to detect GitHub pages and use relative API base or mock fallback seamlessly
    docs_app_js = os.path.join(docs_dir, "js", "app.js")
    if os.path.exists(docs_app_js):
        with open(docs_app_js, "r", encoding="utf-8") as f:
            js_content = f.read()

        # Update API_BASE in docs/js/app.js to gracefully fallback
        js_content = js_content.replace('window.location.origin', "window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1' ? window.location.origin : 'https://agriveda-api-fallback.local'")
        with open(docs_app_js, "w", encoding="utf-8") as f:
            f.write(js_content)

    print("GitHub Pages build created successfully in 'docs/' directory!")

if __name__ == "__main__":
    build_github_pages()
