import React from "react";
import { StyleProps } from "../types";
import { CaptionWrapper, baseTextStyle, easeOutBack } from "./shared";

/**
 * One word at a time, scale-popping in as it's spoken. Punchy / energetic.
 */
export const WordPop: React.FC<StyleProps> = ({ line, time, config }) => {
  // Show the most recent word that has started.
  let idx = -1;
  for (let i = 0; i < line.words.length; i++) {
    if (time >= line.words[i].start) idx = i;
  }
  if (idx < 0) idx = 0;
  const w = line.words[idx];

  const POP = 0.16; // seconds to pop in
  const t = Math.min(Math.max((time - w.start) / POP, 0), 1);
  const scale = 0.7 + 0.3 * easeOutBack(t);

  return (
    <CaptionWrapper config={config}>
      <span
        style={{
          ...baseTextStyle(config),
          fontSize: config.fontSize * 1.25,
          color: config.activeColor,
          display: "inline-block",
          transform: `scale(${scale})`,
        }}
      >
        {w.text}
      </span>
    </CaptionWrapper>
  );
};
