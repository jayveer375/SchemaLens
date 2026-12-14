"use client";
import { useEffect, useState } from "react";

const TABLET_OR_LARGER_QUERY = "(min-width: 768px)";

/**
 * Returns `true` on tablet (>= 768px) and laptop/desktop viewports,
 * `false` on mobile (< 768px), and `null` before client hydration.
 */
export function useIsTabletOrLarger(): boolean | null {
  const [isTabletOrLarger, setIsTabletOrLarger] = useState<boolean | null>(null);

  useEffect(() => {
    const mediaQuery = window.matchMedia(TABLET_OR_LARGER_QUERY);
    const update = () => setIsTabletOrLarger(mediaQuery.matches);

    update();
    mediaQuery.addEventListener("change", update);
    return () => mediaQuery.removeEventListener("change", update);
  }, []);

  return isTabletOrLarger;
}
