import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";
import { StyleConfig } from "../types";

// Heavy social-media style sans. Loaded once, reused by every style.
const { fontFamily } = loadFont("normal", { weights: ["800"] });
export { fontFamily };

/**
 * Anchors the caption block near the bottom of the frame and centers it.
 * Children render as a normal centered text run, so spacing/wrapping are
 * natural (identical to how the browser lays out a sentence).
 */
export const CaptionWrapper: React.FC<{
  config: StyleConfig;
  children: React.ReactNode;
}> = ({ config, children }) => (
  <AbsoluteFill>
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        bottom: config.bottomMargin,
        margin: "0 6%",
        textAlign: "center",
      }}
    >
      {children}
    </div>
  </AbsoluteFill>
);

export const baseTextStyle = (config: StyleConfig): React.CSSProperties => ({
  fontFamily,
  fontWeight: 800,
  fontSize: config.fontSize,
  lineHeight: 1.25,
  color: config.baseColor,
  WebkitTextStroke: `${config.strokeWidth}px ${config.strokeColor}`,
  paintOrder: "stroke fill",
  textTransform: config.uppercase ? "uppercase" : "none",
  textShadow: "0 4px 14px rgba(0,0,0,0.45)",
});

export const easeOutBack = (t: number): number => {
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
};
