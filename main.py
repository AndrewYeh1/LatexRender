import requests

# The endpoint for the TeXLive.net LaTeX CGI API
URL = "https://texlive.net/cgi-bin/latexcgi"

# Your LaTeX source code
latex_source = r"""
\documentclass{article}
\usepackage{amsmath}
\begin{document}

Hello from the TeXLive.net API!

\[
E = mc^2
\]

\end{document}
"""

# Fields required by the API
# You must include filename[] and filecontents[] arrays
files = {
    "filename[]": (None, "document.tex"),  # filename expected by the API
    "filecontents[]": (None, latex_source),
    "engine": (None, "pdflatex"),  # or "xelatex", "lualatex", etc.
    "return": (None, "pdf"),       # pdfjs | pdf | log | make4ht | latexml | lwarp
}

# Send POST request
print("⏳ Sending document to TeXLive.net...")
response = requests.post(URL, files=files)

# Handle response
if response.status_code == 200 and response.headers.get("content-type") == "application/pdf":
    with open("output.pdf", "wb") as f:
        f.write(response.content)
    print("✅ PDF generated successfully: output.pdf")
elif "text/html" in response.headers.get("content-type", ""):
    print("⚠️ Received HTML page instead of PDF — possibly a redirect or PDF.js viewer.")
    with open("output.html", "wb") as f:
        f.write(response.content)
    print("Saved response as output.html for inspection.")
else:
    print("❌ Failed to generate PDF. Server response:")
    print(response.text)
