import React from "react";
import { StyleProps } from "../types";
import { CaptionWrapper, baseTextStyle } from "./shared";

/**
 * Whole line as one continuous text run; the spoken word gets a filled rounded
 * accent box behind it.
 */
export const HighlightBox: React.FC<StyleProps> = ({
  line,
  activeIndex,
  config,
}) => (
  <CaptionWrapper config={config}>
    <span style={baseTextStyle(config)}>
      {line.words.map((w, i) => {
        const active = i === activeIndex;
        return (
          <React.Fragment key={i}>
            {i > 0 ? " " : ""}
            <span
              style={
                active
                  ? {
                      color: "#000000",
                      WebkitTextStroke: "0px",
                      backgroundColor: config.highlightBg,
                      borderRadius: 14,
                      padding: "0.02em 0.14em",
                      boxDecorationBreak: "clone",
                      WebkitBoxDecorationBreak: "clone",
                    }
                  : undefined
              }
            >
              {w.text}
            </span>
          </React.Fragment>
        );
      })}
    </span>
  </CaptionWrapper>
);
