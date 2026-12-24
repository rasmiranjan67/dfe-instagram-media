"use client";
import { useRef } from "react";

// 3D tilt: the card leans toward the pointer and a soft glare follows it. Off for touch and reduced motion.
export default function Tilt3D({ children, className, style }: { children: React.ReactNode; className?: string; style?: React.CSSProperties }) {
  const el = useRef<HTMLElement>(null);
  const ok = () => typeof window !== "undefined" && window.matchMedia("(hover: hover) and (prefers-reduced-motion: no-preference)").matches;
  function move(e: React.PointerEvent) {
    const n = el.current; if (!n || !ok()) return;
    const r = n.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    n.style.setProperty("--ry", `${(x - 0.5) * 16}deg`);
    n.style.setProperty("--rx", `${(0.5 - y) * 12}deg`);
    n.style.setProperty("--gx", `${x * 100}%`);
    n.style.setProperty("--gy", `${y * 100}%`);
    n.classList.add("tilting");
  }
  function leave() { const n = el.current; if (!n) return; n.classList.remove("tilting"); n.style.setProperty("--rx", "0deg"); n.style.setProperty("--ry", "0deg"); }
  return <article ref={el} className={className} style={style} onPointerMove={move} onPointerLeave={leave}>{children}</article>;
}
