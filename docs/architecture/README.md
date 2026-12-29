# The diagrams of /how-it-works/

Each diagram is a Mermaid text file here (`*.mmd`) and an image in
`images/architecture/`. `facts.json` holds the evidence for what is drawn, and
the reason for anything left out.

To change a diagram, edit its text, then `facts.json` if the check asks for it,
and run `render.sh`. Update the words and the image description on
`_pages/how-it-works.md` too.

`check.py` keeps them true:

- Every pull request: each image was made from today's text.
- Weekly, and on pull requests that touch the diagrams: every box, arrow and
  order is compared with FAIR-bioHeaders-Tools and the language repositories. A
  failure says what no longer matches.

A language library is shown as moving over until its own repository says that
it runs on the engine by default. The weekly check fails when that text
changes, which is the moment to redraw its box as solid.
