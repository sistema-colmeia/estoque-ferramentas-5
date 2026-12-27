export type Word = {
  text: string;
  start: number; // seconds
  end: number; // seconds
};

export type Line = {
  start: number;
  end: number;
  words: Word[];
};

export type Transcript = {
  video: string;
  videoPath: string;
  width: number;
  height: number;
  fps: number;
  duration: number;
  durationInFrames: number;
  lines: Line[];
};

/** Visual knobs shared across styles. Overridable per render. */
export type StyleConfig = {
  fontSize: number; // px, relative to a 1080-wide canvas
  baseColor: string; // normal word color
  activeColor: string; // spoken / highlighted word color
  strokeColor: string; // outline color
  strokeWidth: number; // outline thickness px
  highlightBg: string; // background for HighlightBox style
  bottomMargin: number; // distance of caption block from the BOTTOM edge (px)
  uppercase: boolean;
};

export type CaptionStyleId =
  | "karaoke"
  | "wordpop"
  | "highlightbox"
  | "classic";

export type CaptionedVideoProps = {
  /** Video file name placed in public/input/, referenced via staticFile. */
  videoFile: string;
  transcript: Transcript;
  style: CaptionStyleId;
  config?: Partial<StyleConfig>;
};

export type StyleProps = {
  line: Line;
  /** Current time within the composition, in seconds. */
  time: number;
  /** Index of the word being spoken right now in line.words, or -1. */
  activeIndex: number;
  config: StyleConfig;
};

export const DEFAULT_CONFIG: StyleConfig = {
  fontSize: 76,
  baseColor: "#FFFFFF",
  activeColor: "#27E36A",
  strokeColor: "#000000",
  strokeWidth: 12,
  highlightBg: "#27E36A",
  bottomMargin: 200,
  uppercase: false,
};
