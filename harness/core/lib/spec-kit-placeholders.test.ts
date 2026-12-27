import { describe, expect, test } from "bun:test";
import { hasUnresolvedSpecKitPlaceholder } from "./spec-kit-placeholders.ts";

describe("hasUnresolvedSpecKitPlaceholder", () => {
  test("detects Spec Kit template markers", () => {
    expect(hasUnresolvedSpecKitPlaceholder("NEEDS CLARIFICATION" )).toBe(true);
    expect(hasUnresolvedSpecKitPlaceholder("[FEATURE NAME]" )).toBe(true);
    expect(hasUnresolvedSpecKitPlaceholder("[TITLE]" )).toBe(true);
    expect(hasUnresolvedSpecKitPlaceholder("TODO: define acceptance" )).toBe(true);
    expect(hasUnresolvedSpecKitPlaceholder("TODO" )).toBe(true);
  });

  test("does not treat ordinary Portuguese prose as a marker", () => {
    expect(hasUnresolvedSpecKitPlaceholder("método metodológico e todos os critérios" )).toBe(false);
    expect(hasUnresolvedSpecKitPlaceholder("todo o corpus foi documentado" )).toBe(false);
  });
});
