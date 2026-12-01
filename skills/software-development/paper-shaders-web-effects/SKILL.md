---
name: paper-shaders-web-effects
description: "Build and verify Paper Shaders effects for websites, storefronts and product pages."
---

# Paper Shaders web effects

1. Pick a shader that supports the visual goal, such as a restrained mesh gradient behind a product hero. Record where it appears, the palette, animation speed and static fallback.
2. Match the package to the existing frontend. Use the vanilla JavaScript package for direct canvas integration or the React package for React components. Verify the selected shader's options in the official examples for the installed version.
3. Keep product images, prices, text and controls in the normal HTML layout. Put decorative effects behind them and preserve text contrast at every point in the animation. Use a static fallback for reduced motion and when WebGL cannot initialize.
4. Test narrow and wide viewports, keyboard navigation, reduced motion and a device with slower graphics. Measure frame rate and loading cost on the target page. Reduce resolution or stop drawing offscreen if the effect hurts interaction.

Return the implemented effect, fallback behavior and verification results. Preserve the upstream license and notice when redistributing the shader library code.

[Official shader examples](https://shaders.paper.design/) · [Source and license](https://github.com/paper-design/shaders)
