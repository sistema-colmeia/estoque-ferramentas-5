import React from "react";
import {
  AbsoluteFill,
  OffthreadVideo,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { CaptionedVideoProps, DEFAULT_CONFIG } from "./types";
import { STYLES } from "./styles";

export const CaptionedVideo: React.FC<CaptionedVideoProps> = ({
  videoFile,
  transcript,
  style,
  config,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const cfg = { ...DEFAULT_CONFIG, ...config };
  const StyleComp = STYLES[style] ?? STYLES.karaoke;

  // Active line: a small padding keeps the line visible through tiny gaps.
  const line = transcript.lines.find(
    (l) => time >= l.start - 0.05 && time <= l.end + 0.15
  );

  // Word being spoken right now; during the small gap between words, keep the
  // highlight on the most recently started word so it never flickers off.
  let activeIndex = -1;
  if (line) {
    activeIndex = line.words.findIndex((w) => time >= w.start && time < w.end);
    if (activeIndex === -1) {
      for (let i = 0; i < line.words.length; i++) {
        if (time >= line.words[i].start) activeIndex = i;
      }
    }
  }

  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <OffthreadVideo src={staticFile(`input/${videoFile}`)} />
      {line && (
        <StyleComp
          line={line}
          time={time}
          activeIndex={activeIndex}
          config={cfg}
        />
      )}
    </AbsoluteFill>
  );
};
