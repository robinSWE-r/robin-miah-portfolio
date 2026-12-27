# Robin Miah · Portfolio

Cybersecurity portfolio in English and German. Explore my [Linux SOC lab with Wazuh and Python](wazuh-soc-lab.html), [IoT intrusion detection research](research.html), [Linux web server](linux.html), [Docker project](docker.html) and [security operations training](logs.html).

![Hurricane lamp between Abdullahpur and Berlin](lantern.png)

## Preview locally

Open `index.html` for English or `de.html` for German. The site uses static files and has no external runtime dependencies. For local HTTP testing, run `python3 -m http.server 8000 --bind 127.0.0.1` and visit [the local preview](http://127.0.0.1:8000).

## Publishing

The site is ready to serve from the root of `main` on GitHub Pages. Alternatively, run `python3 src/package.py` to create a hosting package and a separate source archive.

## Add a project

1. Duplicate projects/3-docker.json under a new numbered filename. The filename determines sort order.
2. Choose a unique lowercase id using letters and hyphens, such as cloud-audit. Keep the existing IDs for the current case studies. Set repo to the public repository name under robinSWE-r, or use an empty string.
3. Replace stack and both language blocks. Write a question, a short flow with steps separated by → surrounded by spaces, method, result and limit. Use plain text. Include only work you can show.
4. Run `python3 src/build.py` from the portfolio directory to regenerate the two homepages and paired case pages. Open the pages to review both translations. Run `python3 src/package.py` to validate and refresh the archives.

## Updating evidence

The SOC case study uses the synthetic [Python demo](https://github.com/robinSWE-r/wazuh-soc-lab#run-the-demo). The three expandable event rows in src/soc.py show the paired rule matches in automation/enriched.json.

The original BHT plots are shap.png, importance.png and matrix.png. results.csv contains counts from chapters 6–8 of the summer 2026 project report. The research comparison in site.js uses the same counts, in TP, FP, TN, FN order. The threshold simulator uses a separate synthetic dataset. The ticket review is an illustrative permissions exercise. The Docker replay reflects the observations in the repository README.

The TryHackMe profile snapshot is dated December 2026. The selected completed rooms and skills are stored in src/training.py. Update the dated summary in src/build.py and src/cv.py when you have newer evidence. Security+ is exam preparation. Once you earn the certification, update both sources before rebuilding. Edit story.md for the English timeline and storyDE in src/build.py for German. Keep the seven chapters aligned.

The included PDFs are ready to use. To rebuild both CVs, run `python3 src/cv.py` with python-docx and LibreOffice installed. To rebuild the research briefs, run `python3 src/brief.py` with reportlab, pillow and pypdfium2. Check the PDFs and run the package script again after changes.

For ZIP-based hosting, deploy the contents of robin-portfolio.zip. Review the contact address, CV details, image likeness and any publication requirements before publishing.
