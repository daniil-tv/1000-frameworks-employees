# 001 · Inline links

Readers should recognize a link before touching it, follow a long link across lines and see where they have already been when the browser exposes that state.

## Scope

Apply to text links in paragraphs, lists, articles, FAQs and table cells. Keep navigation, standalone calls to action, linked cards and logos under their own component styles. Use a real anchor with an href and a descriptive label.

## Appearance

| State | Behavior |
|---|---|
| Default | Use a distinct link color with a fine, continuous underline. Start at 1 CSS pixel and adjust the offset for the typeface. Keep the line clear of descenders. |
| Visited | Use a separate hue. Keep the underline, type size and weight stable. |
| Hover | Shift the text and underline together to the accent color, including on visited links. Avoid reflow. |
| Keyboard focus | Show a clear outline with breathing room. Keep it visible during hover. |
| Pressed | Reinforce the underline while activation is in progress. |

## Implementation

Use [the reference stylesheet](001-inline-links.css) and opt in with `<a class="text-link" href="/pricing/">Compare plans</a>`. For rich text, map the same rules to the content renderer's inline link component. The light defaults assume white. Set `data-link-theme="dark"` on the surrounding dark section for the sample dark palette. Override the custom properties to match the brand.

The reference uses native underline thickness and offset to keep wrapped text readable. The article uses a translucent bottom border. Here the underline follows the text color so that it remains visible across backgrounds. Preserve the visited-before-hover ordering.

## Acceptance checks

- Inspect the real font in a short sentence and a link spanning two lines at 320 CSS pixels and 200% zoom. Check the line under letters such as g, p and y.
- Check normal-size text contrast of at least 4.5:1 against each actual background for every state. Verify that links remain identifiable in grayscale.
- Tab and Shift+Tab through links. Check that the outline remains visible and unclipped. Use Enter to follow a link. Confirm that touch users can recognize it without hover.
- Visit a local destination, return and inspect the color manually in a browser that permits visited styling. Hover again. Browser privacy restrictions make computed styles unreliable for visited state.
- Confirm that navigation, cards and buttons outside the rule retain their intended styling.

## Sources

[Design inspiration, The Code](https://thecode.media/css-links/) · [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [Use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) · [Focus visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) · [MDN visited links](https://developer.mozilla.org/en-US/docs/Web/CSS/:visited)
