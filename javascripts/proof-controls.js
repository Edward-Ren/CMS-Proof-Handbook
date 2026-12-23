document.addEventListener("DOMContentLoaded", () => {
  const proofSections = document.querySelectorAll(".md-content details");
  if (!proofSections.length) return;

  const controls = document.createElement("div");
  controls.className = "proof-controls";
  controls.setAttribute("role", "group");
  controls.setAttribute("aria-label", "Proof section controls");

  const makeButton = (label, expanded) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "proof-control";
    button.textContent = label;
    button.addEventListener("click", () => {
      proofSections.forEach((section) => { section.open = expanded; });
    });
    return button;
  };

  controls.append(makeButton("Expand all proof steps", true));
  controls.append(makeButton("Collapse all proof steps", false));

  const firstStep = proofSections[0];
  firstStep.parentNode.insertBefore(controls, firstStep);
});
