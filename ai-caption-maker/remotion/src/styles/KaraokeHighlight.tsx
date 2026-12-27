import React from "react";
import { StyleProps } from "../types";
import { CaptionWrapper, baseTextStyle } from "./shared";

/**
 * The reference style: the whole line is one continuous, naturally-spaced text
 * run; the word currently being spoken turns the accent color (green), then the
 * highlight moves to the next word. Rendering as a single text run (with real
 * spaces between words) keeps spacing perfect on lines of any length.
 */
export const KaraokeHighlight: React.FC<StyleProps> = ({
  line,
  activeIndex,
  config,
}) => (
  <CaptionWrapper config={config}>
    <span style={baseTextStyle(config)}>
      {line.words.map((w, i) => (
        <React.Fragment key={i}>
          {i > 0 ? " " : ""}
          <span
            style={{
              color: i === activeIndex ? config.activeColor : config.baseColor,
            }}
          >
            {w.text}
          </span>
        </React.Fragment>
      ))}
    </span>
  </CaptionWrapper>
);
