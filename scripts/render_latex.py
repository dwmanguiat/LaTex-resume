import os
import subprocess
import sys


def render_latex_to_pdf(latex_file):
    # nonstopmode + halt-on-error: never wait for input, exit non-zero on the first error
    subprocess.run(
        ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', latex_file],
        check=True,
    )
    print(f"Successfully rendered {latex_file} to PDF.\n")


def convert_pdf_to_png(pdf_file, output_base):
    # pdftoppm is reliable on Linux and not subject to ImageMagick PDF policy restrictions
    subprocess.run(
        ['pdftoppm', '-r', '300', '-png', '-singlefile', pdf_file, output_base],
        check=True,
    )
    print(f"Successfully converted {pdf_file} to {output_base}.png.")


if __name__ == "__main__":
    latex_file = os.path.abspath('resume.tex')
    pdf_file = os.path.abspath('resume.pdf')
    png_base = os.path.abspath('resume')

    try:
        render_latex_to_pdf(latex_file)
        convert_pdf_to_png(pdf_file, png_base)
    except subprocess.CalledProcessError as e:
        # Fail the CI job so a broken build never gets committed
        print(f"Render failed: {e}", file=sys.stderr)
        sys.exit(1)
