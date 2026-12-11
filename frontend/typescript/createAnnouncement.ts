// Send-announcement page: the rich-text editor, and showing only the
// audience options that apply.

import { enhanceTextarea } from "./lib/richTextEditor";

const message = document.querySelector<HTMLTextAreaElement>("textarea[data-rich-text]");
if (message) enhanceTextarea(message);

// ---- Audience options ----
// Any <fieldset data-show-for-target="X"> is shown while the "target" radio
// with value X is selected, and hidden + disabled otherwise. Disabled inputs
// aren't submitted, so a class picked and then abandoned isn't sent.
// Without JavaScript every option stays visible and the server ignores the
// ones that don't apply.

const radios = document.querySelectorAll<HTMLInputElement>('input[type="radio"][name="target"]');
const sections = document.querySelectorAll<HTMLFieldSetElement>("fieldset[data-show-for-target]");

function selectedTarget(): string | null {
  for (const radio of radios) {
    if (radio.checked) return radio.value;
  }
  return null;
}

function updateSections(): void {
  const target = selectedTarget();
  for (const section of sections) {
    const active = section.dataset["showForTarget"] === target;
    section.hidden = !active;
    section.disabled = !active;
  }
}

for (const radio of radios) {
  radio.addEventListener("change", updateSections);
}

// Apply once on load too, e.g. when the form comes back with errors and
// "Specific grades" is already selected.
updateSections();
