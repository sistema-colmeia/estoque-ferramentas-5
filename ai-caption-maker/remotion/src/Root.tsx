import React from "react";
import { Composition } from "remotion";
import { CaptionedVideo } from "./CaptionedVideo";
import { CaptionedVideoProps } from "./types";
import defaultProps from "./defaultProps.json";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="CaptionedVideo"
      component={CaptionedVideo}
      defaultProps={defaultProps as unknown as CaptionedVideoProps}
      // Dimensions/fps/length come from the transcript of the actual video.
      calculateMetadata={({ props }) => {
        const t = props.transcript;
        return {
          width: t.width,
          height: t.height,
          fps: t.fps,
          durationInFrames: t.durationInFrames,
        };
      }}
    />
  );
};
