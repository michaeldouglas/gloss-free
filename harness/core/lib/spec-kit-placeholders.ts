/** Detect unresolved Spec Kit template markers without matching ordinary prose. */
export function hasUnresolvedSpecKitPlaceholder(markdown: string): boolean {
  const namedMarkers = /(?:NEEDS CLARIFICATION|\[FEATURE NAME\]|\[TITLE\])/i;
  const todoMarker = /\bTODO\b:?/;
  return namedMarkers.test(markdown) || todoMarker.test(markdown);
}
