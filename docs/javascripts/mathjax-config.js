// Semantic brackets used in the lecture notes are not in MathJax's default TeX set.
window.MathJax = window.MathJax || {};
window.MathJax.tex = window.MathJax.tex || {};
window.MathJax.tex.macros = Object.assign(
  {
    llbracket: "\\mathopen{[\\![}",
    rrbracket: "\\mathclose{]\\!]}"
  },
  window.MathJax.tex.macros || {}
);
