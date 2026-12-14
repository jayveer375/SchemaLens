"use client";
import { motion } from "framer-motion";
import { ArrowLeft, Laptop, Smartphone, Tablet } from "lucide-react";

interface PlaygroundDesktopOnlyScreenProps {
  onNavigateBack?: () => void;
}

/**
 * Displayed when a user accesses SQL Playground on a mobile viewport (< 768px).
 * Dispatches "navigateBack" when no explicit handler is passed (e.g. direct route).
 */
export default function PlaygroundDesktopOnlyScreen({
  onNavigateBack,
}: PlaygroundDesktopOnlyScreenProps) {
  const handleBack = () => {
    if (onNavigateBack) {
      onNavigateBack();
    } else if (window.location.pathname === "/playground") {
      window.location.assign("/");
    } else {
      window.dispatchEvent(new CustomEvent("navigateBack"));
    }
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-[70vh] w-full px-4 py-8">
      <div className="w-full max-w-md mb-5">
        <button
          onClick={handleBack}
          className="inline-flex items-center gap-2 text-sm text-[var(--text-muted)] hover:text-[var(--text)] transition-colors"
        >
          <ArrowLeft className="w-4 h-4" />
          Go back
        </button>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.25, ease: [0.16, 1, 0.3, 1] }}
        className="max-w-md w-full rounded-2xl border border-[var(--border)] bg-[var(--card)] p-7 text-center shadow-xl"
      >
        <div
          className="w-16 h-16 rounded-2xl flex items-center justify-center mx-auto mb-4 gap-1"
          style={{ background: "var(--primary-light)", color: "var(--primary)" }}
        >
          <Tablet className="w-6 h-6" />
          <Laptop className="w-7 h-7" />
        </div>

        <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-bold mb-3 border border-[var(--border)] bg-[var(--surface)] text-[var(--text-muted)]">
          <Smartphone className="w-3 h-3" />
          Tablet &amp; Laptop Only
        </div>

        <h2 className="text-xl font-bold mb-2 text-[var(--text)]">
          SQL Playground requires a larger screen
        </h2>
        <p className="text-sm text-[var(--text-muted)] leading-relaxed mb-6">
          The Monaco SQL editor and live ER diagram workspace are only accessible on
          tablet or laptop screen sizes (768px and wider) and are disabled on mobile screens.
        </p>

        <button
          onClick={handleBack}
          className="btn-primary w-full py-2.5 text-sm font-semibold justify-center"
        >
          Go Back
        </button>
      </motion.div>
    </div>
  );
}
