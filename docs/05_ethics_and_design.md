# 05 | Telling the story responsibly

[Back to the story](../README.md) · [Previous](04_visualization_and_analysis.md)

Every row represents a recorded human experience. Our responsibility is to make the story readable without pretending the records answer questions they cannot answer.

## Visual honesty and accessibility

We use Glacier Blue `#0072B2`, a color from the Okabe–Ito palette, with neutral text and backgrounds. Position, length, marker shapes, numerical labels and confidence intervals communicate information beyond hue. Bars begin at zero; rates use meaningful percentage scales; intervals include reference values. Separate count and proportion panels avoid misleading dual axes. Maps use representative points rather than country area.

![Year grid using crosses for absent records and circles for sparse years](../narrative_outputs/glacier_edition/matplotlib/19_year_grid.png)

The year grid distinguishes no records (cross), fewer than 30 records (hollow circle) and observed zero success (light cell). The threshold is a design heuristic, not a significance test or anonymity guarantee.

## Accessibility in practice

We explored the History page using Chrome DevTools to see how our charts appear under different vision conditions. The screenshots below show the results of those visual checks.

| Test | Evidence | Observation |
|---|---|---|
| Achromatopsia | [Screenshot](../accessibility/streamlit/achromatopsia.png) | Marker shapes and trends remain distinguishable |
| Tritanopia | [Screenshot](../accessibility/streamlit/tritanopia.png) | Intensity and labels retain meaning |
| Deuteranopia | [Screenshot](../accessibility/streamlit/deuteranopia.png) | Main encodings remain interpretable |
| Protanopia | [Screenshot](../accessibility/streamlit/protanopia.png) | Main encodings remain interpretable |
| Reduced contrast | [Screenshot](../accessibility/streamlit/reduced_contrast.png) | Pale labels and cells become difficult to see |
| OS text scale 200% | [Screenshot](../accessibility/streamlit/os_text_scale_200.png) | Visible layout remains readable; not a browser zoom test |

## Section 508 and WCAG accessibility approach

We follow design practices informed by the Revised Section 508 Standards, which incorporate WCAG 2.0 Level A and AA requirements for applicable electronic content. We also use WCAG 2.2 as a broader accessibility reference. Our aim is to make the story understandable without depending on color, precise mouse movements or small text alone.

| Accessibility practice | How it relates to our work |
|---|---|
| Use of color (WCAG 1.4.1) | Different shapes, labels and numerical legends communicate meaning beyond hue. |
| Text contrast (1.4.3) | Darker axis labels in the revised app; target 4.5:1 for regular text and 3:1 for large text. |
| Resize text (1.4.4) | Visual check at 200% OS text scaling; this is not equivalent to full browser zoom verification. |
| Text alternatives (1.1.1) | Descriptive Markdown image text and numerical data tables in the revised app help provide alternative ways to understand charts. |
| Keyboard access and focus (2.1.1, 2.4.7) | The revised app includes visible focus styling; complete keyboard operation has not been independently verified. |

These practices and screenshots document our accessibility approach, not a formal Section 508 compliance claim. Full conformance would require broader testing, including keyboard operation, assistive technology, text resizing and all interactive views. Reduced contrast simulation is useful for identifying readability issues, but is not a formal pass/fail contrast test.

References: [Revised Section 508 Standards](https://www.access-board.gov/ict/) · [Section 508 conformance guidance](https://www.section508.gov/develop/applicability-conformance/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## Bias, privacy and limits

- Historical coverage varies; absent observations are not proof of absent climbing.
- Selectively recorded hired staff prevent unbiased occupational risk estimates. Support roles and nonattempts are included in member denominators.
- Citizenship is neither residence nor ethnicity; first-listed standardization loses detail. Recorded sex is not a comprehensive gender measure.
- Repeated people and shared expeditions create dependence. Clustered inference addresses expedition dependence, not every possible dependency or confounder.
- Age and elevation are incomplete. Complete-case selection can change the population. Oxygen is retrospective; avoid causal interpretation, leakage and personal safety forecasts.
- Sparse fatality comparisons are withheld. Aggregates and downloadable cells may still disclose sensitive information; review small groups and identifiers before publication. Individual records should be handled according to source permissions and privacy considerations.
- The dataset ends in 2019 and is not current expedition guidance.

References used by the notebooks: [Okabe–Ito color design](https://jfly.uni-koeln.de/color/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Cleveland and McGill (1984)](https://doi.org/10.1080/01621459.1984.10478080).
