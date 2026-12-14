"use client";
import { useEffect, useState } from "react";
import { motion, AnimatePresence } from "framer-motion";

// Auth
import AuthLayout from "@/components/auth/AuthLayout";
import LoginPage from "@/components/auth/LoginPage";
import RegisterPage from "@/components/auth/RegisterPage";
import ForgotPasswordPage from "@/components/auth/ForgotPasswordPage";
import SetPasswordPage from "@/components/auth/SetPasswordPage";

// Layout
import Sidebar from "@/components/layout/Sidebar";
import Navbar from "@/components/layout/Navbar";

// Pages
import DashboardPage from "@/components/pages/DashboardPage";
import ProjectsPage from "@/components/pages/ProjectsPage";
import ProjectDetailPage from "@/components/pages/ProjectDetailPage";
import HistoryPage from "@/components/pages/HistoryPage";
import SettingsPage from "@/components/pages/SettingsPage";
import AdminPage from "@/components/pages/AdminPage";
import PricingPage from "@/components/pages/PricingPage";
import QuickConvertPage from "@/components/pages/QuickConvertPage";
import GeneratePage from "@/components/pages/GeneratePage";
import MigratePage from "@/components/pages/MigratePage";
import PlaygroundPage from "@/app/playground/page";
import AssistantPage from "@/components/pages/AssistantPage";
import ProfilePage from "@/components/pages/ProfilePage";
import UsagePage from "@/components/pages/UsagePage";
import D2DPage from "@/components/pages/D2DPage";
import AIAssistantPanel from "@/components/AIAssistantPanel";
import LockedFeatureScreen from "@/components/LockedFeatureScreen";
import PlaygroundDesktopOnlyScreen from "@/components/PlaygroundDesktopOnlyScreen";
import { useIsTabletOrLarger } from "@/lib/useIsTabletOrLarger";

import { useStore } from "@/lib/store";
import dynamic from "next/dynamic";
import { LayoutDashboard, FolderOpen, History, Settings, Shield, Menu } from "lucide-react";

const DatabaseScene = dynamic(() => import("@/components/ambient/DatabaseScene"), { ssr: false });

type AuthPage = "login" | "register" | "forgot" | "setPassword";
type AppPage  = "dashboard" | "projects" | "project-detail" | "history" | "quick-convert" | "generate" | "migrate" | "d2d" | "playground" | "assistant" | "pricing" | "profile" | "usage" | "settings" | "admin";

export default function RootPage() {
  const { isAuthenticated, user, sidebarCollapsed, mobileSidebarOpen, setMobileSidebarOpen } = useStore();
  const isTabletOrLarger = useIsTabletOrLarger();
  const [mounted, setMounted] = useState(false);
  const [authPage, setAuthPage] = useState<AuthPage>("login");
  const [appPage, setAppPage] = useState<AppPage>("dashboard");
  const [prevPage, setPrevPage] = useState<AppPage | null>(null);

  useEffect(() => {
    setMounted(true);
    // On mount, if already authenticated as admin → go straight to admin
    if (useStore.getState().isAuthenticated && useStore.getState().user?.role === "admin") {
      setAppPage("admin");
    }
  }, []);

  // When authentication state changes: redirect admin to admin, reset to login on logout
  useEffect(() => {
    if (!mounted) return;
    if (isAuthenticated && user?.role === "admin") {
      setAppPage("admin");
    } else if (!isAuthenticated) {
      // User logged out — reset everything
      setAuthPage("login");
      setAppPage("dashboard");
    }
  }, [isAuthenticated, user?.role, mounted]);

  // Close mobile sidebar on resize to desktop (>= 1024px)
  useEffect(() => {
    const handleResize = () => {
      if (window.innerWidth >= 1024 && useStore.getState().mobileSidebarOpen) {
        useStore.getState().setMobileSidebarOpen(false);
      }
    };
    window.addEventListener("resize", handleResize);
    return () => window.removeEventListener("resize", handleResize);
  }, []);

  // Close mobile sidebar on Escape key
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && useStore.getState().mobileSidebarOpen) {
        useStore.getState().setMobileSidebarOpen(false);
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, []);

  // Listen for navigate events dispatched by gated features (e.g. PlaygroundLocked → Pricing)
  useEffect(() => {
    const handler = (e: Event) => {
      const page = (e as CustomEvent<string>).detail;
      if (page) setAppPage(page as AppPage);
    };
    window.addEventListener("navigate", handler);
    return () => window.removeEventListener("navigate", handler);
  }, []);

  // Listen for navigateBack events dispatched by locked-feature screens that
  // have no access to the navigate prop (e.g. PlaygroundPage, which is
  // rendered without pageProps).
  useEffect(() => {
    const handler = () => {
      setPrevPage((prev) => {
        if (prev) {
          setAppPage(prev);
          return null;
        }
        setAppPage("dashboard");
        return null;
      });
    };
    window.addEventListener("navigateBack", handler);
    return () => window.removeEventListener("navigateBack", handler);
  }, []);

  if (!mounted) return null;

  // â”€â”€ Not logged in: show auth screens â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
  if (!isAuthenticated) {
    return (
      <AuthLayout>
        <AnimatePresence mode="wait">
          {authPage === "login" && (
            <motion.div key="login" initial={{opacity:0,y:8}} animate={{opacity:1,y:0}} exit={{opacity:0,y:-8}} transition={{duration:0.2}}>
              <LoginPage onNavigate={(p) => {
                if (p === "dashboard") {
                  // Use the current user state or wait for it to be updated
                  const loggedInUser = useStore.getState().user;
                  setAppPage(loggedInUser?.role === "admin" ? "admin" : "dashboard");
                } else {
                  setAuthPage(p as AuthPage);
                }
              }} />
            </motion.div>
          )}
          {authPage === "register" && (
            <motion.div key="register" initial={{opacity:0,y:8}} animate={{opacity:1,y:0}} exit={{opacity:0,y:-8}} transition={{duration:0.2}}>
              <RegisterPage onNavigate={(p) => {
                if (p === "dashboard") setAppPage("dashboard");
                else setAuthPage(p as AuthPage);
              }} />
            </motion.div>
          )}
          {authPage === "forgot" && (
            <motion.div key="forgot" initial={{opacity:0,y:8}} animate={{opacity:1,y:0}} exit={{opacity:0,y:-8}} transition={{duration:0.2}}>
              <ForgotPasswordPage onNavigate={(p) => setAuthPage(p as AuthPage)} />
            </motion.div>
          )}
          {authPage === "setPassword" && (
            <motion.div key="setPassword" initial={{opacity:0,y:8}} animate={{opacity:1,y:0}} exit={{opacity:0,y:-8}} transition={{duration:0.2}}>
              <SetPasswordPage onNavigate={(p) => {
                if (p === "dashboard") setAppPage("dashboard");
                else setAuthPage(p as AuthPage);
              }} />
            </motion.div>
          )}
        </AnimatePresence>
      </AuthLayout>
    );
  }

  // â”€â”€ Logged in: main app â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
  const ml = sidebarCollapsed ? 72 : 248;

  const navigate = (page: string) => {
    if (page === "admin" && user?.role !== "admin") return;
    // Only save prev if it's a different page
    if ((page as AppPage) !== appPage) {
      setPrevPage(appPage);
    }
    setAppPage(page as AppPage);
  };

  const navigateBack = () => {
    if (prevPage && prevPage !== appPage) {
      setAppPage(prevPage);
      setPrevPage(null);
    } else {
      setAppPage("dashboard");
      setPrevPage(null);
    }
  };

  const renderPage = () => {
    const pageProps = { onNavigate: navigate, onNavigateBack: navigateBack };

    // Playground is only accessible on tablet & laptop/desktop viewports (>= 768px)
    if (appPage === "playground" && isTabletOrLarger === false) {
      return <PlaygroundDesktopOnlyScreen onNavigateBack={navigateBack} />;
    }

    // ── Plan gates ──────────────────────────────────────────────────────────
    const { getSubscription } = useStore.getState();
    const planId = getSubscription().planId;

    // Pages that require Pro or higher
    const proPages: AppPage[] = ["playground", "history"];
    // Pages that require Ultimate
    const ultimatePages: AppPage[] = ["generate", "d2d", "assistant"];

    if (planId === "free" && proPages.includes(appPage)) {
      const titles: Record<string, string> = {
        playground: "SQL Playground",
        history: "History & Audit Log",
      };
      const descs: Record<string, string> = {
        playground: "Write, run and visualize SQL with Monaco editor and live ER diagrams — available on the Pro plan.",
        history: "View, search and re-use every past conversion across all tools — available on the Pro plan.",
      };
      const features: Record<string, { icon: string; text: string }[]> = {
        playground: [
          { icon: "⚡", text: "Monaco SQL editor" },
          { icon: "🔀", text: "Live ER diagrams" },
          { icon: "📋", text: "Format & download SQL" },
          { icon: "📜", text: "Query history (50 runs)" },
        ],
        history: [
          { icon: "🕐", text: "Full conversion history" },
          { icon: "🔍", text: "Search & filter by tool" },
          { icon: "📋", text: "Copy or download SQL" },
          { icon: "🗑️", text: "Delete or clear history" },
        ],
      };
      return (
        <LockedFeatureScreen
          title={titles[appPage]}
          description={descs[appPage]}
          features={features[appPage]}
          requiredPlan="pro"
          upgradePrice="₹199 / month"
          onNavigateBack={navigateBack}
          onUpgrade={() => navigate("pricing")}
        />
      );
    }

    if (planId !== "ultimate" && ultimatePages.includes(appPage)) {
      const titles: Record<string, string> = {
        generate:  "Schema Generator",
        d2d:       "Diagram to Diagram",
        assistant: "AI Assistant",
      };
      const descs: Record<string, string> = {
        generate:  "Generate ER diagrams and SQL from plain English descriptions — available on the Ultimate plan.",
        d2d:       "Convert diagrams between types (ER, Flowchart, DFD, Class, Sequence) — available on the Ultimate plan.",
        assistant: "Ask questions about your schema, get SQL queries and instant AI help — available on the Ultimate plan.",
      };
      const features: Record<string, { icon: string; text: string }[]> = {
        generate:  [
          { icon: "✏️", text: "Describe in plain English" },
          { icon: "📊", text: "Auto ER diagram generation" },
          { icon: "💾", text: "Multi-dialect SQL DDL" },
          { icon: "🤖", text: "AI SQL assistant" },
        ],
        d2d: [
          { icon: "🔀", text: "ER → Flowchart → DFD" },
          { icon: "🏗️", text: "Class & Sequence diagrams" },
          { icon: "📤", text: "Export & share diagrams" },
          { icon: "⚡", text: "AI-powered conversion" },
        ],
        assistant: [
          { icon: "🤖", text: "Schema Q&A" },
          { icon: "✍️", text: "SQL query generation" },
          { icon: "🔍", text: "Schema analysis" },
          { icon: "💡", text: "Best practice tips" },
        ],
      };
      return (
        <LockedFeatureScreen
          title={titles[appPage]}
          description={descs[appPage]}
          features={features[appPage]}
          requiredPlan="ultimate"
          upgradePrice="₹699 / month"
          onNavigateBack={navigateBack}
          onUpgrade={() => navigate("pricing")}
        />
      );
    }
    // ── End plan gates ──────────────────────────────────────────────────────

    switch (appPage) {
      case "dashboard":      return <DashboardPage {...pageProps} />;
      case "projects":       return <ProjectsPage  {...pageProps} />;
      case "project-detail": return <ProjectDetailPage {...pageProps} />;
      case "history":        return <HistoryPage   {...pageProps} />;
      case "quick-convert":  return <QuickConvertPage {...pageProps} />;
      case "generate":       return <GeneratePage {...pageProps} />;
      case "migrate":        return <MigratePage {...pageProps} />;
      case "d2d":            return <D2DPage {...pageProps} />;
      case "playground":     return <PlaygroundPage />;
      case "assistant":      return <AssistantPage {...pageProps} />;
      case "pricing":        return <PricingPage />;
      case "profile":        return <ProfilePage {...pageProps} />;
      case "settings":       return <SettingsPage {...pageProps} />;
      case "admin":
        if (user?.role !== "admin") return <div className="text-red-500 p-8">Access denied</div>;
        return <AdminPage />;
      default:
        return <DashboardPage {...pageProps} />;
    }
  };

  return (
    <div className="flex min-h-screen bg-[var(--surface)]">
      {/* Backdrop overlay for mobile drawer */}
      <AnimatePresence>
        {mobileSidebarOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            onClick={() => setMobileSidebarOpen(false)}
            className="fixed inset-0 z-40 bg-black/60 backdrop-blur-xs lg:hidden"
            aria-hidden="true"
          />
        )}
      </AnimatePresence>

      <Sidebar page={appPage} onNavigate={navigate} />

      <div
        style={{ "--main-ml": `${ml}px` } as React.CSSProperties}
        className="app-main flex-1 flex flex-col min-h-screen min-w-0 max-w-full overflow-x-hidden ml-0 lg:ml-[var(--main-ml)] transition-[margin-left] duration-[250ms] ease-[cubic-bezier(0.16,1,0.3,1)]"
      >
        <Navbar onNavigate={navigate} page={appPage} />

        <main className="flex-1 pt-[57px] relative overflow-hidden flex flex-col min-w-0 w-full">
          {appPage === "dashboard" && <DatabaseScene />}
          {appPage === "playground" || appPage === "assistant" ? (
            <AnimatePresence mode="wait">
              <motion.div
                key={appPage}
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                transition={{ duration: 0.15 }}
                className="flex-1 min-h-0 w-full flex flex-col"
              >
                {renderPage()}
              </motion.div>
            </AnimatePresence>
          ) : (
            <div className="w-full px-3 sm:px-6 md:px-8 py-4 sm:py-7 transition-all duration-[250ms]">
              <AnimatePresence mode="wait">
                <motion.div
                  key={appPage}
                  initial={{ opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -8 }}
                  transition={{ duration: 0.2 }}
                >
                  {renderPage()}
                </motion.div>
              </AnimatePresence>
            </div>
          )}
        </main>
      </div>

      {/* Mobile Bottom Navigation */}
      <nav className="mobile-nav" aria-label="Mobile navigation">
        {[
          { id: "dashboard", label: "Home", icon: LayoutDashboard },
          { id: "projects", label: "Projects", icon: FolderOpen },
          { id: "menu", label: "Menu", icon: Menu, isToggle: true },
          { id: "history", label: "History", icon: History },
          ...(user?.role === "admin"
            ? [{ id: "admin", label: "Admin", icon: Shield }]
            : [{ id: "settings", label: "Settings", icon: Settings }]),
        ].map((item) => {
          const Icon = item.icon;
          if (item.isToggle) {
            return (
              <button
                key="menu-toggle"
                onClick={() => setMobileSidebarOpen((prev) => !prev)}
                className={mobileSidebarOpen ? "active" : ""}
                aria-label="Toggle navigation menu"
                title="Toggle Menu"
              >
                <Icon size={18} />
                <span>Menu</span>
              </button>
            );
          }
          return (
            <button
              key={item.id}
              onClick={() => {
                setMobileSidebarOpen(false);
                navigate(item.id);
              }}
              className={appPage === item.id ? "active" : ""}
            >
              <Icon size={18} />
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>

      <AIAssistantPanel />
    </div>
  );
}

