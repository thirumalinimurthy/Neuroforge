
import { useRef, useState, type FormEvent, type PointerEvent } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  Activity,
  ArrowRight,
  Atom,
  BrainCircuit,
  ChartNoAxesCombined,
  ChevronLeft,
  ChevronRight,
  Command,
  Database,
  Dna,
  FlaskConical,
  LockKeyhole,
  LogOut,
  MessageCircle,
  Send,
  Sparkles,
  Terminal,
  X,
  Zap,
  Gauge,
  Microscope,
} from "lucide-react";
import "./index.css";

const sections = [
  {
    name: "Discovery Engine",
    subtitle: "The intelligence behind algorithm discovery",
    icon: BrainCircuit,
  },
  {
    name: "Evolution Chamber",
    subtitle: "Watch candidate algorithms evolve",
    icon: Dna,
  },
  {
    name: "Experiment Lab",
    subtitle: "Design and execute experiments",
    icon: FlaskConical,
  },
  {
    name: "Performance Arena",
    subtitle: "Compare optimization strategies",
    icon: ChartNoAxesCombined,
  },
  {
    name: "Genome Inspector",
    subtitle: "Explore candidate configurations",
    icon: Atom,
  },
  {
    name: "Research Archive",
    subtitle: "Your experiments and findings",
    icon: Database,
  },
];

function Login({ onEnter }: { onEnter: () => void }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  return (
    <main className="login-screen">
      <div className="login-glow glow-one" />
      <div className="login-glow glow-two" />

      <nav className="topbar">
        <div className="brand">
          <BrainCircuit /> NEUROFORGE
          <span> / RESEARCH SYSTEM</span>
        </div>
        <div className="system-status">
          <i /> SYSTEM INITIALIZED
        </div>
      </nav>

      <div className="login-layout">
        <section className="login-intro">
          <div className="eyebrow">
            <Sparkles size={14} /> AUTONOMOUS ALGORITHM DISCOVERY
          </div>

          <h1>
            Intelligence
            <br />
            in <span>evolution.</span>
          </h1>

          <p className="intro-copy">
            A research environment for discovering, evolving and
            understanding machine learning algorithms.
          </p>

          <div className="login-stats">
            <div>
              <strong>01</strong>
              <span>DISCOVER</span>
            </div>
            <div>
              <strong>02</strong>
              <span>EVOLVE</span>
            </div>
            <div>
              <strong>03</strong>
              <span>ANALYZE</span>
            </div>
          </div>

          <div className="orbit-art">
            <div className="orbit orbit-a" />
            <div className="orbit orbit-b" />
            <div className="orbit-core">
              <BrainCircuit size={42} />
            </div>

            {Array.from({ length: 8 }).map((_, i) => (
              <i key={i} className={`orbit-node node-${i}`} />
            ))}
          </div>
        </section>

        <motion.section
          className="login-card"
          initial={{ opacity: 0, y: 24 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
        >
          <div className="card-mark">
            <Command size={21} />
          </div>

          <div className="eyebrow">RESEARCH ACCESS / 001</div>
          <h2>Enter the lab.</h2>
          <p>Access your algorithm discovery workspace.</p>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              onEnter();
            }}
          >
            <label>EMAIL ADDRESS</label>
            <input
              type="email"
              placeholder="researcher@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />

            <label>PASSWORD</label>
            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />

            <button className="primary-button" type="submit">
              ENTER WORKSPACE <ArrowRight size={17} />
            </button>
          </form>

          <div className="prototype-note">
            <LockKeyhole size={13} />
            FRONTEND PROTOTYPE — AUTHENTICATION NOT YET CONNECTED
          </div>
        </motion.section>
      </div>

      <footer className="login-footer">
        <span>NEUROFORGE © 2026</span>
        <span>BUILT FOR ALGORITHMIC RESEARCH</span>
      </footer>
    </main>
  );
}

function Workspace({ onLogout }: { onLogout: () => void }) {
  const [active, setActive] = useState(0);
  const [chatOpen, setChatOpen] = useState(true);
  const [direction, setDirection] = useState(1);

  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Welcome to NeuroForge. I'm your research companion. I can explain the platform, help you design experiments and interpret recorded results.",
    },
  ]);

  const [draft, setDraft] = useState("");

  const swipeStart = useRef<{ x: number; y: number } | null>(null);

  const section = sections[active];
  const Icon = section.icon;

  function goTo(next: number) {
    if (next < 0 || next >= sections.length || next === active) return;

    setDirection(next > active ? 1 : -1);
    setActive(next);
  }

  function onPointerDown(e: PointerEvent<HTMLDivElement>) {
    if (e.pointerType === "mouse" && e.button !== 0) return;

    const target = e.target as HTMLElement;

    if (
      target.closest(
        "button, input, textarea, select, a, form"
      )
    ) {
      return;
    }

    swipeStart.current = {
      x: e.clientX,
      y: e.clientY,
    };
  }

  function onPointerUp(e: PointerEvent<HTMLDivElement>) {
    if (!swipeStart.current) return;

    const dx = e.clientX - swipeStart.current.x;
    const dy = e.clientY - swipeStart.current.y;

    swipeStart.current = null;

    if (
      Math.abs(dx) > 65 &&
      Math.abs(dx) > Math.abs(dy) * 1.25
    ) {
      goTo(active + (dx < 0 ? 1 : -1));
    }
  }

  function sendMessage(e: FormEvent) {
    e.preventDefault();

    const message = draft.trim();

    if (!message) return;

    setMessages((m) => [
      ...m,
      { role: "user", text: message },
    ]);

    setDraft("");
  }

  return (
    <main className="workspace">
      <aside className="sidebar">
        <div className="brand sidebar-brand">
          <BrainCircuit /> NEUROFORGE
        </div>

        <div className="workspace-label">
          RESEARCH ENVIRONMENT
        </div>

        <div className="nav-list">
          {sections.map((item, i) => {
            const ItemIcon = item.icon;

            return (
              <button
                key={item.name}
                className={`nav-item ${
                  active === i ? "selected" : ""
                }`}
                onClick={() => goTo(i)}
              >
                <ItemIcon size={18} />
                <span>{item.name}</span>
                {active === i && <i />}
              </button>
            );
          })}
        </div>

        <div className="sidebar-bottom">
          <div className="profile">
            <div className="avatar">N</div>
            <div>
              <b>Researcher</b>
              <small>LOCAL PROTOTYPE</small>
            </div>
          </div>

          <button className="nav-item" onClick={onLogout}>
            <LogOut size={17} />
            Exit workspace
          </button>
        </div>
      </aside>

      <section className="main-area">
        <header className="workspace-topbar">
          <div className="breadcrumb">
            NEUROFORGE <span>/</span> WORKSPACE <span>/</span>{" "}
            {section.name.toUpperCase()}
          </div>

          <div className="top-actions">
            <span className="live-status">
              <i /> RESEARCH SYSTEM
            </span>

            <button
              className="icon-button"
              onClick={() => setChatOpen(!chatOpen)}
              aria-label="Toggle research companion"
            >
              <MessageCircle size={18} />
            </button>
          </div>
        </header>

        <div className="workspace-content">
          <div className="section-heading">
            <div>
              <div className="eyebrow">
                RESEARCH MODULE / 0{active + 1}
              </div>

              <h1>
                {section.name}
                <span>.</span>
              </h1>

              <p>{section.subtitle}</p>
            </div>

            <div className="section-icon">
              <Icon size={27} />
            </div>
          </div>

          <div
            className="swipe-stage"
            onPointerDown={onPointerDown}
            onPointerUp={onPointerUp}
            onPointerCancel={() => {
              swipeStart.current = null;
            }}
          >
            <AnimatePresence
              mode="wait"
              initial={false}
              custom={direction}
            >
              <motion.div
                key={active}
                className="module-content"
                custom={direction}
                initial={{
                  opacity: 0,
                  x: direction * 70,
                  scale: 0.985,
                }}
                animate={{
                  opacity: 1,
                  x: 0,
                  scale: 1,
                }}
                exit={{
                  opacity: 0,
                  x: direction * -55,
                  scale: 0.99,
                }}
                transition={{
                  duration: 0.38,
                  ease: [0.22, 1, 0.36, 1],
                }}
              >
                {active === 0 && <Discovery />}
                {active === 1 && <Evolution />}
                {active === 2 && <Lab />}
                {active === 3 && <Arena />}
                {active === 4 && <Genome />}
                {active === 5 && <Archive />}
              </motion.div>
            </AnimatePresence>
          </div>

          <div className="swipe-hint">
            <span className="swipe-arrows">← →</span>
            SWIPE OR DRAG TO EXPLORE
            <span className="hint-line" />
          </div>

          <div className="section-controls">
            <button
              disabled={active === 0}
              onClick={() => goTo(active - 1)}
            >
              <ChevronLeft size={17} /> PREVIOUS
            </button>

            <div className="section-dots">
              {sections.map((s, i) => (
                <button
                  aria-label={s.name}
                  key={s.name}
                  onClick={() => goTo(i)}
                  className={
                    i === active ? "active-dot" : ""
                  }
                />
              ))}
            </div>

            <button
              disabled={active === 5}
              onClick={() => goTo(active + 1)}
            >
              NEXT <ChevronRight size={17} />
            </button>
          </div>
        </div>
      </section>

      {chatOpen && (
        <aside className="assistant-panel">
          <div className="assistant-header">
            <div className="assistant-avatar">
              <Sparkles size={18} />
            </div>

            <div>
              <b>Research Companion</b>
              <small>
                <i /> PLATFORM GUIDE
              </small>
            </div>

            <button
              className="icon-button"
              onClick={() => setChatOpen(false)}
              aria-label="Close companion"
            >
              <X size={17} />
            </button>
          </div>

          <div className="assistant-context">
            <span>ACTIVE MODULE</span>
            <b>{section.name}</b>
          </div>

          <div className="chat-messages">
            {messages.map((m, i) => (
              <div
                key={i}
                className={`chat-message ${m.role}`}
              >
                {m.text}
              </div>
            ))}
          </div>

          <div className="suggestions">
            <button
              onClick={() =>
                setDraft("Explain this research module.")
              }
            >
              Explain this module
            </button>

            <button
              onClick={() =>
                setDraft("How do I run an experiment?")
              }
            >
              How do experiments work?
            </button>
          </div>

          <form className="chat-input" onSubmit={sendMessage}>
            <input
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
              placeholder="Ask your research companion..."
            />

            <button type="submit" aria-label="Send message">
              <Send size={17} />
            </button>
          </form>

          <div className="assistant-disclaimer">
            UI PREVIEW · AI SERVICE NOT CONNECTED
          </div>
        </aside>
      )}
    </main>
  );
}

function Panel({
  title,
  value,
  detail,
  icon: Icon,
}: any) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span>{title}</span>
        <Icon size={17} />
      </div>

      <strong>{value}</strong>
      <small>{detail}</small>
    </div>
  );
}

function Discovery() {
  return (
    <>
      <div className="hero-card">
        <div className="eyebrow">
          THE CENTRAL RESEARCH QUESTION
        </div>

        <h2>
          Can algorithms
          <br />
          discover <span>better algorithms?</span>
        </h2>

        <p>
          NeuroForge investigates whether evolutionary
          optimization can discover stronger machine learning
          configurations under controlled computational budgets.
        </p>

        <div className="hero-tags">
          <span>EVOLUTIONARY SEARCH</span>
          <span>RANDOM SEARCH</span>
          <span>STANDARD BASELINES</span>
        </div>

        <div className="hero-symbol">
          <BrainCircuit size={100} />
        </div>
      </div>

      <div className="metrics-grid">
        <Panel
          title="OPTIMIZATION METHODS"
          value="03"
          detail="Three competing approaches"
          icon={Activity}
        />

        <Panel
          title="MODEL FAMILIES"
          value="03"
          detail="Tree-based ML models"
          icon={Atom}
        />

        <Panel
          title="RESEARCH STATUS"
          value="01"
          detail="Initial prototype"
          icon={Terminal}
        />
      </div>

      <div className="info-card">
        <div className="eyebrow">RESEARCH PRINCIPLE</div>
        <h3>Evidence before conclusions.</h3>
        <p>
          Every comparison must use controlled data splits,
          reproducible seeds, consistent evaluation protocols
          and transparent reporting.
        </p>
      </div>
    </>
  );
}

function Evolution() {
  return (
    <div className="visual-card evolution-card">
      <div className="eyebrow">
        EVOLUTIONARY SYSTEM / CONCEPT PREVIEW
      </div>

      <h2>From candidate to candidate.</h2>

      <p>
        This is an illustrative system preview. Live candidate
        lineage will be rendered from actual optimizer records
        once connected.
      </p>

      <div className="evolution-visual">
        <div className="evo-orbit orbit-left">
          <span />
          <span />
          <span />
        </div>

        <div className="evo-node">GEN 00</div>
        <div className="evo-connector">
          SELECTION + MUTATION
        </div>

        <div className="evo-children">
          <span />
          <span />
          <span />
          <span />
        </div>

        <div className="evo-node bright">GEN 01</div>

        <div className="evo-orbit orbit-right">
          <span />
          <span />
        </div>
      </div>

      <div className="info-card">
        <h3>Selection · Recombination · Mutation</h3>
        <p>
          Inspect how candidate configurations are selected,
          recombined and mutated across generations.
        </p>
      </div>
    </div>
  );
}

function Lab() {
  return (
    <div className="visual-card">
      <div className="eyebrow">
        EXPERIMENT CONFIGURATION
      </div>

      <h2>Design your next experiment.</h2>

      <p>
        The configuration interface will connect to the
        experiment API in the next integration stage.
      </p>

      <div className="config-grid">
        <Panel
          title="MODEL FAMILIES"
          value="03"
          detail="Decision Tree · Random Forest · Gradient Boosting"
          icon={Atom}
        />

        <Panel
          title="PRIMARY METRIC"
          value="F1"
          detail="Macro-F1"
          icon={ChartNoAxesCombined}
        />
      </div>

      <div className="info-card">
        <h3>Current backend capabilities</h3>
        <p>
          Evolutionary search, random search, predefined
          standard baselines and cross-validation fitness
          evaluation.
        </p>
      </div>
    </div>
  );
}

function Arena() {
  return (
    <div className="visual-card arena-card">
      <div className="arena-backglow" />

      <div className="arena-topline">
        <div className="eyebrow">
          COMPARATIVE ANALYSIS / LIVE DATA PENDING
        </div>

        <div className="arena-status">
          <i /> AWAITING EXPERIMENT API
        </div>
      </div>

      <div className="arena-title-row">
        <div>
          <h2>
            Performance <span>Arena.</span>
          </h2>
          <p>
            Three search strategies. One controlled evaluation
            protocol.
          </p>
        </div>

        <div className="arena-emblem">
          <ChartNoAxesCombined size={34} />
        </div>
      </div>

      <div className="arena-visual">
        <div className="arena-gridlines">
          <i />
          <i />
          <i />
          <i />
          <i />
        </div>

        <div className="arena-orbit orbit-one" />
        <div className="arena-orbit orbit-two" />

        <div className="arena-core">
          <div className="core-inner">
            <Gauge size={31} />
            <b>BENCHMARK</b>
            <small>ENGINE</small>
          </div>
        </div>

        <div className="float-chip chip-evo">
          <Dna size={15} />
          <span>EVOLUTIONARY</span>
          <b>SEARCH</b>
        </div>

        <div className="float-chip chip-random">
          <Zap size={15} />
          <span>RANDOM</span>
          <b>SEARCH</b>
        </div>

        <div className="float-chip chip-standard">
          <Microscope size={15} />
          <span>STANDARD</span>
          <b>BASELINE</b>
        </div>

        <div className="arena-spark spark-a" />
        <div className="arena-spark spark-b" />
        <div className="arena-spark spark-c" />
      </div>

      <div className="arena-methods">
        <div className="method-card method-evo">
          <div className="method-icon">
            <Dna size={18} />
          </div>
          <div>
            <b>Evolutionary Search</b>
            <small>Population · Selection · Mutation</small>
          </div>
          <span className="method-pending">PENDING</span>
        </div>

        <div className="method-card method-random">
          <div className="method-icon">
            <Zap size={18} />
          </div>
          <div>
            <b>Random Search</b>
            <small>Sampled configurations</small>
          </div>
          <span className="method-pending">PENDING</span>
        </div>

        <div className="method-card method-standard">
          <div className="method-icon">
            <Microscope size={18} />
          </div>
          <div>
            <b>Standard Baseline</b>
            <small>Predefined configurations</small>
          </div>
          <span className="method-pending">PENDING</span>
        </div>
      </div>

      <div className="arena-chart">
        <div className="chart-heading">
          <div>
            <span className="eyebrow">
              FITNESS TRAJECTORY
            </span>
            <h3>Search progress over evaluations</h3>
          </div>

          <span className="chart-empty-label">
            NO MEASUREMENTS LOADED
          </span>
        </div>

        <div className="empty-chart">
          <div className="chart-y-labels">
            <span>1.0</span>
            <span>0.75</span>
            <span>0.50</span>
            <span>0.25</span>
            <span>0.0</span>
          </div>

          <div className="chart-plot">
            <div className="chart-grid">
              <i />
              <i />
              <i />
              <i />
              <i />
            </div>

            <div className="chart-placeholder">
              <Activity size={19} />
              <span>
                Connect an experiment report to plot measured
                fitness.
              </span>
            </div>
          </div>
        </div>

        <div className="chart-x-label">
          <span>LOWER EVALUATION COUNT</span>
          <span>COMPUTE BUDGET →</span>
        </div>
      </div>

      <div className="arena-footnote">
        <LockKeyhole size={13} />
        Scores, rankings and trajectories are intentionally
        withheld until measured experiment data is connected.
      </div>
    </div>
  );
}

function Genome() {
  return (
    <div className="visual-card">
      <div className="eyebrow">
        CANDIDATE CONFIGURATION
      </div>

      <h2>Inside the genome.</h2>

      <p>
        Each candidate represents a model family, hyperparameter
        configuration and feature-selection strategy.
      </p>

      <div className="genome-block">
        <div>
          <span>MODEL FAMILY</span>
          <b>
            Decision Tree / Random Forest / Gradient Boosting
          </b>
        </div>

        <div>
          <span>HYPERPARAMETERS</span>
          <b>
            Depth · Estimators · Learning rate · Split rules
          </b>
        </div>

        <div>
          <span>LINEAGE</span>
          <b>Parent candidates · Generation · Candidate ID</b>
        </div>

        <div>
          <span>FITNESS</span>
          <b>Cross-validation score</b>
        </div>
      </div>
    </div>
  );
}

function Archive() {
  return (
    <div className="visual-card">
      <div className="eyebrow">
        EXPERIMENT HISTORY
      </div>

      <h2>Research archive.</h2>

      <p>
        Your experiment records will be stored and searchable
        here.
      </p>

      <div className="archive-entry">
        <div className="archive-icon">
          <Database />
        </div>

        <div>
          <b>First comparison experiment</b>
          <small>
            Breast cancer dataset · Initial prototype
          </small>
        </div>

        <span className="archive-status">LOCAL REPORT</span>
      </div>

      <div className="info-card">
        <h3>Next milestone</h3>
        <p>
          Persistent experiment storage, dataset metadata,
          run comparisons and downloadable research reports.
        </p>
      </div>
    </div>
  );
}

export default function App() {
  const [entered, setEntered] = useState(false);

  return (
    <AnimatePresence mode="wait">
      {entered ? (
        <motion.div
          key="workspace"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
        >
          <Workspace onLogout={() => setEntered(false)} />
        </motion.div>
      ) : (
        <motion.div
          key="login"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
        >
          <Login onEnter={() => setEntered(true)} />
        </motion.div>
      )}
    </AnimatePresence>
  );
}
