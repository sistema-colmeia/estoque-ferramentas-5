import React from "react";
import { CaptionStyleId, StyleProps } from "../types";
import { KaraokeHighlight } from "./KaraokeHighlight";
import { WordPop } from "./WordPop";
import { HighlightBox } from "./HighlightBox";
import { Classic } from "./Classic";

export const STYLES: Record<CaptionStyleId, React.FC<StyleProps>> = {
  karaoke: KaraokeHighlight,
  wordpop: WordPop,
  highlightbox: HighlightBox,
  classic: Classic,
};
