import React from "react";
import { StyleProps } from "../types";
import { CaptionWrapper, baseTextStyle } from "./shared";

/**
 * Clean minimal subtitles: whole line, white text + outline, no per-word highlight.
 */
export const Classic: React.FC<StyleProps> = ({ line, config }) => (
  <CaptionWrapper config={config}>
    <span style={baseTextStyle(config)}>
      {line.words.map((w) => w.text).join(" ")}
    </span>
  </CaptionWrapper>
);
