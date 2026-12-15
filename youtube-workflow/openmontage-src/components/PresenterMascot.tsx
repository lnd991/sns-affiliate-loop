import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

// Deterministic presenter mascots: bob, blink, and "talk" (mouth opens and
// closes) based only on the local frame inside its Sequence, so renders are
// seek-safe and reproducible. A speech bubble shows the current point label.
// Variants: robot (default), cat, fox, penguin, dog, rabbit, bear, owl,
// human, ai, panda, turtle, pigeon — rotate them across scenes and across
// videos (see variation.py), with one representative per blog category
// (desk=bear, device=robot, network=owl, learn=human, business=fox, ai=ai).

export type PresenterVariant =
  | "robot"
  | "cat"
  | "fox"
  | "penguin"
  | "dog"
  | "rabbit"
  | "bear"
  | "owl"
  | "human"
  | "ai"
  | "panda"
  | "turtle"
  | "pigeon";

interface PresenterMascotProps {
  label?: string;
  accentColor?: string;
  position?: string;
  /** Per-video-frame audio loudness envelope (0-1) for pseudo lip-sync. */
  envelope?: number[];
  /** Global video frame at which this overlay's Sequence starts. */
  startFrame?: number;
  scale?: number;
  /** Which character to draw. Defaults to the robot. */
  variant?: PresenterVariant | string;
}

const INK = "#0F172A";

const RobotSvg: React.FC<{ accent: string; blink: number; mouthOpen: number; waveArm: number }> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <line x1="150" y1="38" x2="150" y2="64" stroke={INK} strokeWidth="7" strokeLinecap="round" />
    <circle cx="150" cy="30" r="13" fill={accent} stroke={INK} strokeWidth="6" />
    <circle cx="66" cy="128" r="16" fill={accent} stroke={INK} strokeWidth="6" />
    <circle cx="234" cy="128" r="16" fill={accent} stroke={INK} strokeWidth="6" />
    <rect x="70" y="60" width="160" height="130" rx="42" fill="#F8FAFC" stroke={INK} strokeWidth="7" />
    <ellipse cx="118" cy="118" rx="11" ry={14 * blink} fill={INK} />
    <ellipse cx="182" cy="118" rx="11" ry={14 * blink} fill={INK} />
    <circle cx="122" cy="112" r="3.5" fill="#FFFFFF" />
    <circle cx="186" cy="112" r="3.5" fill="#FFFFFF" />
    <circle cx="96" cy="146" r="10" fill={accent} opacity="0.55" />
    <circle cx="204" cy="146" r="10" fill={accent} opacity="0.55" />
    <ellipse cx="150" cy="152" rx="17" ry={mouthOpen + 3} fill={INK} />
    <path d="M105 195 L195 195 L212 268 Q150 284 88 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <circle cx="150" cy="232" r="13" fill="#F8FAFC" stroke={INK} strokeWidth="5" />
    <g transform={`rotate(${-18 + waveArm} 98 208)`}>
      <line x1="98" y1="208" x2="58" y2="172" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="98" y1="208" x2="58" y2="172" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="56" cy="170" r="11" fill="#F8FAFC" stroke={INK} strokeWidth="5" />
    </g>
    <g transform={`rotate(${-24 + 6 * Math.sin(waveArm * 2)} 202 208)`}>
      <line x1="202" y1="208" x2="246" y2="176" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="202" y1="208" x2="246" y2="176" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="56" cy="170" r="0" fill="none" />
      <line x1="246" y1="176" x2="278" y2="122" stroke="#F59E0B" strokeWidth="7" strokeLinecap="round" />
      <circle cx="280" cy="118" r="9" fill="#F59E0B" stroke={INK} strokeWidth="5" />
    </g>
  </svg>
);

const CatSvg: React.FC<{ accent: string; blink: number; mouthOpen: number; waveArm: number }> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    {/* ears */}
    <polygon points="76,84 96,16 148,52" fill="#94A3B8" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <polygon points="224,84 204,16 152,52" fill="#94A3B8" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <polygon points="92,66 102,34 128,54" fill="#F9A8D4" />
    <polygon points="208,66 198,34 172,54" fill="#F9A8D4" />
    {/* head */}
    <ellipse cx="150" cy="128" rx="86" ry="70" fill="#E2E8F0" stroke={INK} strokeWidth="7" />
    <line x1="128" y1="66" x2="130" y2="84" stroke={INK} strokeWidth="5" strokeLinecap="round" />
    <line x1="150" y1="62" x2="150" y2="82" stroke={INK} strokeWidth="5" strokeLinecap="round" />
    <line x1="172" y1="66" x2="170" y2="84" stroke={INK} strokeWidth="5" strokeLinecap="round" />
    <ellipse cx="118" cy="122" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="122" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="117" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="117" r="3" fill="#FFFFFF" />
    <polygon points="143,140 157,140 150,150" fill="#F472B6" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
    <ellipse cx="150" cy="163" rx="13" ry={mouthOpen + 2} fill={INK} />
    <circle cx="96" cy="148" r="10" fill="#F9A8D4" opacity="0.7" />
    <circle cx="204" cy="148" r="10" fill="#F9A8D4" opacity="0.7" />
    {/* whiskers */}
    <line x1="66" y1="142" x2="30" y2="134" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    <line x1="66" y1="156" x2="32" y2="162" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    <line x1="234" y1="142" x2="270" y2="134" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    <line x1="234" y1="156" x2="268" y2="162" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    {/* sweater body */}
    <path d="M105 198 L195 198 L210 268 Q150 284 90 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <path d="M150 222 c-6-8-18-2-18 7 0 7 8 11 18 17 10-6 18-10 18-17 0-9-12-15-18-7z" fill="#FFFFFF" opacity="0.9" />
    <g transform={`rotate(${-18 + waveArm} 100 212)`}>
      <line x1="100" y1="212" x2="62" y2="176" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="212" x2="62" y2="176" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="174" r="11" fill="#E2E8F0" stroke={INK} strokeWidth="5" />
    </g>
    {/* right paw holding a small book */}
    <line x1="200" y1="214" x2="232" y2="238" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="200" y1="214" x2="232" y2="238" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <g transform="rotate(-12 244 250)">
      <rect x="226" y="232" width="38" height="44" rx="5" fill="#38BDF8" stroke={INK} strokeWidth="5" />
      <rect x="232" y="240" width="26" height="5" fill="#FFFFFF" />
      <rect x="232" y="250" width="26" height="5" fill="#FFFFFF" />
    </g>
  </svg>
);

const FoxSvg: React.FC<{ accent: string; blink: number; mouthOpen: number; waveArm: number }> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    {/* tail behind body */}
    <path d="M205 250 q70-14 66-74 q-2-28-24-34 q6 44-18 66 q-18 17-40 16z" fill="#F97316" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
    <path d="M247 142 q6 44-18 66 q-8 8-19 12 q22-26 20-54 q10-12 17-24z" fill="#FFF7ED" />
    {/* ears */}
    <polygon points="72,92 82,18 138,52" fill="#EA580C" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <polygon points="228,92 218,18 162,52" fill="#EA580C" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <polygon points="86,72 92,36 122,54" fill="#FDBA74" />
    <polygon points="214,72 208,36 178,54" fill="#FDBA74" />
    {/* head with pointed chin */}
    <polygon points="150,212 66,118 76,58 150,76 224,58 234,118" fill="#FB923C" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <polygon points="150,212 92,150 108,132 150,160 192,132 208,150" fill="#FFF7ED" />
    <ellipse cx="118" cy="124" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="124" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="119" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="119" r="3" fill="#FFFFFF" />
    <ellipse cx="150" cy="166" rx="14" ry="9" fill={INK} />
    <ellipse cx="150" cy="184" rx="11" ry={mouthOpen + 1} fill={INK} />
    {/* sweater body */}
    <path d="M105 216 L195 216 L210 268 Q150 284 90 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <circle cx="150" cy="242" r="10" fill="#FFFFFF" opacity="0.9" stroke={INK} strokeWidth="4" />
    <g transform={`rotate(${-18 + waveArm} 100 222)`}>
      <line x1="100" y1="222" x2="62" y2="186" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="222" x2="62" y2="186" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="184" r="11" fill="#FB923C" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="200" y1="224" x2="230" y2="248" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="200" y1="224" x2="230" y2="248" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <circle cx="232" cy="250" r="11" fill="#FB923C" stroke={INK} strokeWidth="5" />
  </svg>
);

const PenguinSvg: React.FC<{ accent: string; blink: number; mouthOpen: number; waveArm: number }> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="286" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    {/* feet */}
    <ellipse cx="115" cy="276" rx="26" ry="10" fill="#F59E0B" stroke={INK} strokeWidth="5" />
    <ellipse cx="185" cy="276" rx="26" ry="10" fill="#F59E0B" stroke={INK} strokeWidth="5" />
    {/* body/head combined */}
    <ellipse cx="150" cy="168" rx="92" ry="112" fill="#1E293B" stroke={INK} strokeWidth="7" />
    <ellipse cx="150" cy="196" rx="58" ry="74" fill="#F8FAFC" />
    <ellipse cx="118" cy="108" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="108" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="103" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="103" r="3" fill="#FFFFFF" />
    <circle cx="96" cy="132" r="10" fill="#F9A8D4" opacity="0.7" />
    <circle cx="204" cy="132" r="10" fill="#F9A8D4" opacity="0.7" />
    {/* beak: upper fixed, lower opens with the envelope */}
    <polygon points="134,122 166,122 150,136" fill="#F59E0B" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
    <polygon points="138,134 162,134 150,134" fill="#D97706" />
    <ellipse cx="150" cy={140 + mouthOpen * 0.4} rx={10 + mouthOpen * 0.3} ry={3 + mouthOpen * 0.7} fill="#92400E" />
    {/* scarf */}
    <path d="M84 158 q66 26 132 0 l-4 26 q-62 22-124 0z" fill={accent} stroke={INK} strokeWidth="5" strokeLinejoin="round" />
    <rect x="196" y="172" width="22" height="44" rx="8" fill={accent} stroke={INK} strokeWidth="5" transform="rotate(8 207 194)" />
    {/* flippers */}
    <g transform={`rotate(${-16 + waveArm} 62 180)`}>
      <ellipse cx="52" cy="196" rx="17" ry="42" fill="#1E293B" stroke={INK} strokeWidth="6" transform="rotate(24 52 196)" />
    </g>
    <ellipse cx="248" cy="196" rx="17" ry="42" fill="#1E293B" stroke={INK} strokeWidth="6" transform="rotate(-24 248 196)" />
  </svg>
);

type SvgProps = { accent: string; blink: number; mouthOpen: number; waveArm: number };

const DogSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <ellipse cx="60" cy="128" rx="28" ry="54" fill="#92400E" stroke={INK} strokeWidth="7" transform="rotate(18 60 128)" />
    <ellipse cx="240" cy="128" rx="28" ry="54" fill="#92400E" stroke={INK} strokeWidth="7" transform="rotate(-18 240 128)" />
    <ellipse cx="150" cy="130" rx="86" ry="70" fill="#FBBF24" stroke={INK} strokeWidth="7" />
    <ellipse cx="104" cy="106" rx="26" ry="20" fill="#B45309" opacity="0.85" transform="rotate(-18 104 106)" />
    <ellipse cx="118" cy="120" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="120" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="115" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="115" r="3" fill="#FFFFFF" />
    <ellipse cx="150" cy="160" rx="40" ry="28" fill="#FFF7ED" stroke={INK} strokeWidth="5" />
    <ellipse cx="150" cy="148" rx="13" ry="10" fill={INK} />
    <ellipse cx="150" cy="166" rx="11" ry={mouthOpen * 0.55 + 2} fill={INK} />
    <ellipse cx="150" cy="186" rx="11" ry="6" fill="#F472B6" stroke={INK} strokeWidth="3" />
    <path d="M92 198 q58 22 116 0 l-5 20 q-53 18-106 0z" fill="#DC2626" stroke={INK} strokeWidth="5" strokeLinejoin="round" />
    <circle cx="150" cy="222" r="9" fill="#FDE047" stroke={INK} strokeWidth="4" />
    <path d="M105 232 L195 232 L208 268 Q150 284 92 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <g transform={`rotate(${-18 + waveArm} 100 240)`}>
      <line x1="100" y1="242" x2="64" y2="210" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="242" x2="64" y2="210" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="62" cy="208" r="11" fill="#FBBF24" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="198" y1="244" x2="226" y2="262" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="198" y1="244" x2="226" y2="262" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <g transform="rotate(-24 240 262)">
      <rect x="228" y="256" width="26" height="12" rx="6" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
      <circle cx="228" cy="256" r="8" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
      <circle cx="228" cy="268" r="8" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
      <circle cx="254" cy="256" r="8" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
      <circle cx="254" cy="268" r="8" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
    </g>
  </svg>
);

const RabbitSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <g transform="rotate(-8 112 92)">
      <ellipse cx="112" cy="56" rx="21" ry="60" fill="#F8FAFC" stroke={INK} strokeWidth="7" />
      <ellipse cx="112" cy="60" rx="10" ry="42" fill="#F9A8D4" />
    </g>
    <g transform="rotate(10 190 92)">
      <ellipse cx="190" cy="56" rx="21" ry="60" fill="#F8FAFC" stroke={INK} strokeWidth="7" />
      <ellipse cx="190" cy="60" rx="10" ry="42" fill="#F9A8D4" />
    </g>
    <ellipse cx="150" cy="148" rx="80" ry="64" fill="#F8FAFC" stroke={INK} strokeWidth="7" />
    <ellipse cx="118" cy="136" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="136" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="131" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="131" r="3" fill="#FFFFFF" />
    <ellipse cx="150" cy="154" rx="8" ry="6" fill="#F472B6" stroke={INK} strokeWidth="3" />
    <ellipse cx="150" cy="170" rx="10" ry={mouthOpen * 0.5 + 2} fill={INK} />
    <rect x="143" y="162" width="14" height="13" rx="3" fill="#FFFFFF" stroke={INK} strokeWidth="3" />
    <line x1="150" y1="162" x2="150" y2="175" stroke={INK} strokeWidth="2.5" />
    <circle cx="92" cy="162" r="11" fill="#F9A8D4" opacity="0.7" />
    <circle cx="208" cy="162" r="11" fill="#F9A8D4" opacity="0.7" />
    <line x1="70" y1="156" x2="36" y2="148" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    <line x1="230" y1="156" x2="264" y2="148" stroke={INK} strokeWidth="4" strokeLinecap="round" />
    <path d="M105 210 L195 210 L208 268 Q150 284 92 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <circle cx="150" cy="240" r="11" fill="#FFFFFF" opacity="0.9" />
    <g transform={`rotate(${-18 + waveArm} 100 222)`}>
      <line x1="100" y1="222" x2="62" y2="188" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="222" x2="62" y2="188" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="186" r="11" fill="#F8FAFC" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="198" y1="226" x2="226" y2="248" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="198" y1="226" x2="226" y2="248" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <g transform="rotate(24 238 258)">
      <polygon points="230,246 246,246 238,280" fill="#FB923C" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
      <ellipse cx="232" cy="242" rx="10" ry="6" fill="#22C55E" transform="rotate(-30 232 242)" />
      <ellipse cx="244" cy="242" rx="10" ry="6" fill="#16A34A" transform="rotate(30 244 242)" />
    </g>
    <g transform="translate(196 84)">
      <circle cx="-10" cy="0" r="10" fill="#EC4899" stroke={INK} strokeWidth="4" />
      <circle cx="10" cy="0" r="10" fill="#EC4899" stroke={INK} strokeWidth="4" />
      <circle cx="0" cy="0" r="6" fill="#FDE047" stroke={INK} strokeWidth="3" />
    </g>
  </svg>
);

const BearSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <circle cx="80" cy="66" r="27" fill="#B45309" stroke={INK} strokeWidth="7" />
    <circle cx="220" cy="66" r="27" fill="#B45309" stroke={INK} strokeWidth="7" />
    <circle cx="80" cy="66" r="13" fill="#FDE68A" />
    <circle cx="220" cy="66" r="13" fill="#FDE68A" />
    <ellipse cx="150" cy="134" rx="84" ry="72" fill="#D97706" stroke={INK} strokeWidth="7" />
    <ellipse cx="118" cy="122" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="182" cy="122" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="121" cy="117" r="3" fill="#FFFFFF" />
    <circle cx="185" cy="117" r="3" fill="#FFFFFF" />
    <ellipse cx="150" cy="166" rx="42" ry="31" fill="#FDE68A" stroke={INK} strokeWidth="5" />
    <ellipse cx="150" cy="154" rx="14" ry="10" fill={INK} />
    <ellipse cx="150" cy="174" rx="12" ry={mouthOpen * 0.55 + 2} fill={INK} />
    <path d="M105 204 L195 204 L210 268 Q150 284 90 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <ellipse cx="150" cy="244" rx="26" ry="18" fill="#A7F3D0" opacity="0.85" />
    <g transform={`rotate(${-18 + waveArm} 100 218)`}>
      <line x1="100" y1="218" x2="62" y2="184" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="218" x2="62" y2="184" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="182" r="11" fill="#D97706" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="198" y1="222" x2="224" y2="244" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="198" y1="222" x2="224" y2="244" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <g>
      <polygon points="226,240 258,240 252,276 232,276" fill="#F59E0B" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
      <rect x="230" y="252" width="24" height="12" rx="3" fill="#FEF3C7" stroke={INK} strokeWidth="3" />
    </g>
  </svg>
);

const OwlSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="286" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <polygon points="70,84 58,44 104,64" fill="#0F766E" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
    <polygon points="230,84 242,44 196,64" fill="#0F766E" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
    <ellipse cx="114" cy="278" rx="22" ry="9" fill="#F59E0B" stroke={INK} strokeWidth="4" />
    <ellipse cx="186" cy="278" rx="22" ry="9" fill="#F59E0B" stroke={INK} strokeWidth="4" />
    <ellipse cx="150" cy="164" rx="92" ry="112" fill="#14B8A6" stroke={INK} strokeWidth="7" />
    <ellipse cx="150" cy="196" rx="56" ry="70" fill="#FEF3C7" />
    <path d="M118 196 q10 12 20 0 M142 196 q10 12 20 0 M166 196 q10 12 20 0" stroke="#0F766E" strokeWidth="4" fill="none" strokeLinecap="round" />
    <path d="M124 226 q10 12 20 0 M148 226 q10 12 20 0 M172 226 q10 12 20 0" stroke="#0F766E" strokeWidth="4" fill="none" strokeLinecap="round" />
    <circle cx="118" cy="106" r="31" fill="#FFFFFF" stroke={INK} strokeWidth="5" />
    <circle cx="182" cy="106" r="31" fill="#FFFFFF" stroke={INK} strokeWidth="5" />
    <ellipse cx="118" cy="106" rx="11" ry={15 * blink} fill={INK} />
    <ellipse cx="182" cy="106" rx="11" ry={15 * blink} fill={INK} />
    <circle cx="121" cy="100" r="3.5" fill="#FFFFFF" />
    <circle cx="185" cy="100" r="3.5" fill="#FFFFFF" />
    <polygon points="140,132 160,132 150,146" fill="#F59E0B" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
    <ellipse cx="150" cy={148 + mouthOpen * 0.35} rx={9 + mouthOpen * 0.3} ry={2.5 + mouthOpen * 0.6} fill="#92400E" />
    <path d="M104 160 q46 20 92 0 l-4 22 q-42 16-84 0z" fill={accent} stroke={INK} strokeWidth="5" strokeLinejoin="round" />
    <g transform={`rotate(${-16 + waveArm} 60 178)`}>
      <ellipse cx="52" cy="194" rx="17" ry="44" fill="#0F766E" stroke={INK} strokeWidth="6" transform="rotate(22 52 194)" />
    </g>
    <ellipse cx="248" cy="194" rx="17" ry="44" fill="#0F766E" stroke={INK} strokeWidth="6" transform="rotate(-22 248 194)" />
  </svg>
);

const HumanSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <path d="M105 200 L195 200 L212 268 Q150 284 88 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <path d="M138 204 L162 204 L150 230 Z" fill="#F8FAFC" opacity="0.9" />
    <ellipse cx="150" cy="130" rx="72" ry="78" fill="#FFDBAC" stroke={INK} strokeWidth="7" />
    <path d="M76 126 q-4-72 74-74 q78 2 74 74 q-26-44-74-46 q-48 2-74 46z" fill="#78350F" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
    <ellipse cx="120" cy="134" rx="10" ry={13 * blink} fill={INK} />
    <ellipse cx="180" cy="134" rx="10" ry={13 * blink} fill={INK} />
    <circle cx="123" cy="129" r="3" fill="#FFFFFF" />
    <circle cx="183" cy="129" r="3" fill="#FFFFFF" />
    <path d="M104 116 q14-8 28-2 M168 114 q14-6 28 2" stroke={INK} strokeWidth="4" fill="none" strokeLinecap="round" />
    <circle cx="96" cy="158" r="10" fill="#FDA4AF" opacity="0.8" />
    <circle cx="204" cy="158" r="10" fill="#FDA4AF" opacity="0.8" />
    <ellipse cx="150" cy="166" rx="13" ry={mouthOpen * 0.6 + 2} fill={INK} />
    {/* headphones */}
    <path d="M74 132 q4-84 76-86 q72 2 76 86" stroke={INK} strokeWidth="14" fill="none" strokeLinecap="round" />
    <path d="M74 132 q4-84 76-86 q72 2 76 86" stroke={accent} strokeWidth="8" fill="none" strokeLinecap="round" />
    <rect x="58" y="118" width="30" height="52" rx="13" fill={accent} stroke={INK} strokeWidth="6" />
    <rect x="212" y="118" width="30" height="52" rx="13" fill={accent} stroke={INK} strokeWidth="6" />
    <path d="M226 196 q-4 42-34 52" stroke={INK} strokeWidth="5" fill="none" strokeLinecap="round" />
    <circle cx="190" cy="250" r="7" fill={accent} stroke={INK} strokeWidth="4" />
    <g transform={`rotate(${-18 + waveArm} 100 216)`}>
      <line x1="100" y1="216" x2="62" y2="182" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="216" x2="62" y2="182" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="180" r="11" fill="#FFDBAC" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="198" y1="218" x2="226" y2="242" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="198" y1="218" x2="226" y2="242" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <circle cx="228" cy="244" r="11" fill="#FFDBAC" stroke={INK} strokeWidth="5" />
  </svg>
);

const AiSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="274" rx="70" ry="11" fill="rgba(0,0,0,0.3)" />
    <line x1="150" y1="42" x2="150" y2="64" stroke={INK} strokeWidth="7" strokeLinecap="round" />
    <circle cx="150" cy="34" r="12" fill={accent} stroke={INK} strokeWidth="6" />
    <circle cx="150" cy="148" r="84" fill="#1E293B" stroke={INK} strokeWidth="7" />
    <circle cx="150" cy="148" r="66" fill="#0F172A" />
    <ellipse cx="122" cy="136" rx="11" ry={15 * blink} fill={accent} />
    <ellipse cx="178" cy="136" rx="11" ry={15 * blink} fill={accent} />
    <ellipse cx="150" cy="172" rx="15" ry={mouthOpen * 0.6 + 3} fill={accent} />
    <circle cx="96" cy="196" r="5" fill={accent} opacity="0.7" />
    <circle cx="204" cy="196" r="5" fill={accent} opacity="0.7" />
    <circle cx="150" cy="222" r="6" fill="#F8FAFC" opacity="0.85" />
    {/* orbit ring + satellites (behind/over orb edges) */}
    <ellipse cx="150" cy="152" rx="118" ry="27" fill="none" stroke={accent} strokeWidth="8" opacity="0.9" transform="rotate(-16 150 152)" />
    <circle cx="42" cy="186" r="10" fill="#FDE047" stroke={INK} strokeWidth="4" />
    <circle cx="258" cy="122" r="8" fill="#F472B6" stroke={INK} strokeWidth="4" />
    {/* floating hands */}
    <g transform={`rotate(${-14 + waveArm} 58 150)`}>
      <ellipse cx="52" cy="142" rx="13" ry="17" fill="#F8FAFC" stroke={INK} strokeWidth="5" transform="rotate(20 52 142)" />
    </g>
    <g transform={`rotate(${10 + waveArm * 0.6} 244 172)`}>
      <ellipse cx="250" cy="180" rx="13" ry="17" fill="#F8FAFC" stroke={INK} strokeWidth="5" transform="rotate(-20 250 180)" />
    </g>
    <path d="M36 84 l4 10 10 4 -10 4 -4 10 -4-10 -10-4 10-4z" fill="#FDE047" stroke={INK} strokeWidth="2.5" strokeLinejoin="round" />
    <path d="M258 226 l3 8 8 3 -8 3 -3 8 -3-8 -8-3 8-3z" fill="#FDE047" stroke={INK} strokeWidth="2.5" strokeLinejoin="round" />
  </svg>
);

const PandaSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <circle cx="76" cy="64" r="28" fill="#111827" stroke={INK} strokeWidth="7" />
    <circle cx="224" cy="64" r="28" fill="#111827" stroke={INK} strokeWidth="7" />
    <circle cx="76" cy="64" r="13" fill="#F472B6" />
    <circle cx="224" cy="64" r="13" fill="#F472B6" />
    <ellipse cx="150" cy="132" rx="86" ry="72" fill="#F8FAFC" stroke={INK} strokeWidth="7" />
    <ellipse cx="114" cy="122" rx="21" ry="27" fill="#111827" transform="rotate(18 114 122)" />
    <ellipse cx="186" cy="122" rx="21" ry="27" fill="#111827" transform="rotate(-18 186 122)" />
    <ellipse cx="116" cy="124" rx="8" ry={11 * blink} fill="#FFFFFF" />
    <ellipse cx="184" cy="124" rx="8" ry={11 * blink} fill="#FFFFFF" />
    <circle cx="116" cy="126" r="3.5" fill={INK} />
    <circle cx="184" cy="126" r="3.5" fill={INK} />
    <ellipse cx="150" cy="152" rx="12" ry="9" fill={INK} />
    <ellipse cx="150" cy="168" rx="11" ry={mouthOpen * 0.55 + 2} fill={INK} />
    <circle cx="90" cy="156" r="9" fill="#FDA4AF" opacity="0.8" />
    <circle cx="210" cy="156" r="9" fill="#FDA4AF" opacity="0.8" />
    <path d="M105 202 L195 202 L210 268 Q150 284 90 268 Z" fill={accent} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
    <ellipse cx="150" cy="242" rx="24" ry="17" fill="#F8FAFC" opacity="0.9" />
    <g transform={`rotate(${-18 + waveArm} 100 216)`}>
      <line x1="100" y1="216" x2="62" y2="182" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="100" y1="216" x2="62" y2="182" stroke={accent} strokeWidth="7" strokeLinecap="round" />
      <circle cx="60" cy="180" r="11" fill="#F8FAFC" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="198" y1="220" x2="224" y2="242" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="198" y1="220" x2="224" y2="242" stroke={accent} strokeWidth="7" strokeLinecap="round" />
    <g transform="rotate(14 238 252)">
      <rect x="232" y="226" width="12" height="52" rx="6" fill="#22C55E" stroke={INK} strokeWidth="4" />
      <line x1="232" y1="240" x2="244" y2="240" stroke={INK} strokeWidth="3" />
      <line x1="232" y1="256" x2="244" y2="256" stroke={INK} strokeWidth="3" />
      <ellipse cx="228" cy="222" rx="14" ry="7" fill="#16A34A" transform="rotate(-32 228 222)" />
      <ellipse cx="248" cy="222" rx="14" ry="7" fill="#22C55E" transform="rotate(32 248 222)" />
    </g>
  </svg>
);

const TurtleSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="284" rx="92" ry="12" fill="rgba(0,0,0,0.35)" />
    <ellipse cx="92" cy="276" rx="24" ry="10" fill="#86EFAC" stroke={INK} strokeWidth="5" />
    <ellipse cx="208" cy="276" rx="24" ry="10" fill="#86EFAC" stroke={INK} strokeWidth="5" />
    {/* shell body */}
    <ellipse cx="150" cy="200" rx="104" ry="82" fill="#16A34A" stroke={INK} strokeWidth="7" />
    <ellipse cx="150" cy="216" rx="62" ry="52" fill="#FDE68A" stroke={INK} strokeWidth="5" />
    <path d="M96 176 q28-22 54 0 q26-22 54 0" stroke="#14532D" strokeWidth="4" fill="none" opacity="0.7" />
    <path d="M104 208 q24-18 46 0 q22-18 46 0" stroke="#14532D" strokeWidth="4" fill="none" opacity="0.7" />
    {/* head */}
    <line x1="138" y1="126" x2="140" y2="142" stroke="#86EFAC" strokeWidth="16" strokeLinecap="round" />
    <line x1="162" y1="126" x2="160" y2="142" stroke="#86EFAC" strokeWidth="16" strokeLinecap="round" />
    <circle cx="150" cy="102" r="44" fill="#86EFAC" stroke={INK} strokeWidth="7" />
    <circle cx="134" cy="98" r="17" fill="none" stroke={INK} strokeWidth="4" />
    <circle cx="166" cy="98" r="17" fill="none" stroke={INK} strokeWidth="4" />
    <line x1="151" y1="98" x2="149" y2="98" stroke={INK} strokeWidth="4" />
    <ellipse cx="134" cy="100" rx="6" ry={8 * blink} fill={INK} />
    <ellipse cx="166" cy="100" rx="6" ry={8 * blink} fill={INK} />
    <ellipse cx="150" cy="122" rx="10" ry={mouthOpen * 0.5 + 2} fill={INK} />
    <circle cx="122" cy="116" r="8" fill="#4ADE80" opacity="0.9" />
    <circle cx="178" cy="116" r="8" fill="#4ADE80" opacity="0.9" />
    {/* arms: left waves, right holds an open book */}
    <g transform={`rotate(${-16 + waveArm} 62 198)`}>
      <line x1="64" y1="200" x2="34" y2="172" stroke={INK} strokeWidth="13" strokeLinecap="round" />
      <line x1="64" y1="200" x2="34" y2="172" stroke="#16A34A" strokeWidth="7" strokeLinecap="round" />
      <circle cx="32" cy="170" r="11" fill="#86EFAC" stroke={INK} strokeWidth="5" />
    </g>
    <line x1="236" y1="200" x2="256" y2="222" stroke={INK} strokeWidth="13" strokeLinecap="round" />
    <line x1="236" y1="200" x2="256" y2="222" stroke="#16A34A" strokeWidth="7" strokeLinecap="round" />
    <g transform="rotate(-8 252 236)">
      <path d="M228 224 q12-8 24 0 q12-8 24 0 l0 26 q-12-8-24 0 q-12-8-24 0z" fill="#F8FAFC" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
      <line x1="252" y1="224" x2="252" y2="250" stroke={INK} strokeWidth="3" />
      <path d="M234 232 q6-3 12 0 M258 232 q6-3 12 0" stroke={accent} strokeWidth="3" fill="none" />
    </g>
  </svg>
);

const PigeonSvg: React.FC<SvgProps> = ({ accent, blink, mouthOpen, waveArm }) => (
  <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
    <ellipse cx="150" cy="286" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
    <polygon points="116,264 150,240 184,264 196,282 104,282" fill="none" stroke="none" />
    {/* tail feathers */}
    <polygon points="118,252 182,252 206,282 94,282" fill="#64748B" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
    <line x1="132" y1="254" x2="122" y2="280" stroke={INK} strokeWidth="3.5" />
    <line x1="150" y1="254" x2="150" y2="282" stroke={INK} strokeWidth="3.5" />
    <line x1="168" y1="254" x2="178" y2="280" stroke={INK} strokeWidth="3.5" />
    {/* feet */}
    <path d="M126 278 v10 M114 288 h24 M174 278 v10 M162 288 h24" stroke="#F59E0B" strokeWidth="5" strokeLinecap="round" />
    {/* body */}
    <ellipse cx="150" cy="176" rx="90" ry="106" fill="#94A3B8" stroke={INK} strokeWidth="7" />
    <ellipse cx="150" cy="202" rx="56" ry="68" fill="#E2E8F0" />
    {/* iridescent neck */}
    <path d="M112 146 q38 24 76 0 l-4 26 q-34 18-68 0z" fill="#14B8A6" opacity="0.85" />
    <path d="M112 146 q38 24 76 0 l-4 26 q-34 18-68 0z" fill="none" stroke={INK} strokeWidth="4" />
    {/* eyes */}
    <circle cx="118" cy="102" r="13" fill="#F97316" stroke={INK} strokeWidth="4" />
    <circle cx="182" cy="102" r="13" fill="#F97316" stroke={INK} strokeWidth="4" />
    <ellipse cx="118" cy="102" rx="6" ry={8 * blink} fill={INK} />
    <ellipse cx="182" cy="102" rx="6" ry={8 * blink} fill={INK} />
    <circle cx="120" cy="99" r="2" fill="#FFFFFF" />
    <circle cx="184" cy="99" r="2" fill="#FFFFFF" />
    {/* beak + envelope (bobs with narration) */}
    <polygon points="140,118 160,118 150,132" fill="#F59E0B" stroke={INK} strokeWidth="4" strokeLinejoin="round" />
    <g transform={`translate(0 ${mouthOpen * 0.25}) rotate(-5 150 150)`}>
      <rect x="124" y="134" width="52" height="36" rx="4" fill="#F8FAFC" stroke={INK} strokeWidth="4" />
      <path d="M124 138 L150 156 L176 138" fill="none" stroke={INK} strokeWidth="3.5" />
      <circle cx="150" cy="158" r="5" fill={accent} stroke={INK} strokeWidth="3" />
    </g>
    {/* wings */}
    <g transform={`rotate(${-14 + waveArm} 64 184)`}>
      <ellipse cx="56" cy="198" rx="18" ry="46" fill="#64748B" stroke={INK} strokeWidth="6" transform="rotate(24 56 198)" />
      <path d="M44 186 q10 6 20 2 M50 204 q10 6 20 2" stroke="#E2E8F0" strokeWidth="4" fill="none" />
    </g>
    <ellipse cx="244" cy="198" rx="18" ry="46" fill="#64748B" stroke={INK} strokeWidth="6" transform="rotate(-24 244 198)" />
    <path d="M236 186 q10 6 20 2 M230 204 q10 6 20 2" stroke="#E2E8F0" strokeWidth="4" fill="none" />
  </svg>
);

export const PresenterMascot: React.FC<PresenterMascotProps> = ({
  label,
  accentColor = "#22D3EE",
  position = "bottom-left",
  envelope,
  startFrame = 0,
  scale = 1,
  variant = "robot",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const entrance = spring({ frame, fps, config: { damping: 14, stiffness: 90 } });
  const envIdx = Math.min(startFrame + frame, (envelope?.length ?? 1) - 1);
  const env = envelope ? envelope[Math.max(0, envIdx)] ?? 0 : Math.abs(Math.sin(frame * 0.45));
  const bob = Math.sin(frame * 0.06) * 6 + env * 3;
  const tilt = Math.sin(frame * 0.04) * 2;
  const blink = frame % 130 < 7 ? 0.15 : 1;
  const mouthOpen = 2 + env * 16;
  const waveArm = 10 * Math.sin(frame * 0.12);
  const isRight = position === "bottom-right";

  const svg =
    variant === "cat" ? (
      <CatSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "fox" ? (
      <FoxSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "penguin" ? (
      <PenguinSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "dog" ? (
      <DogSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "rabbit" ? (
      <RabbitSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "bear" ? (
      <BearSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "owl" ? (
      <OwlSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "human" ? (
      <HumanSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "ai" ? (
      <AiSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "panda" ? (
      <PandaSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "turtle" ? (
      <TurtleSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : variant === "pigeon" ? (
      <PigeonSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    ) : (
      <RobotSvg accent={accentColor} blink={blink} mouthOpen={mouthOpen} waveArm={waveArm} />
    );

  return (
    <div
      style={{
        position: "absolute",
        bottom: 36,
        left: isRight ? undefined : 40,
        right: isRight ? 40 : undefined,
        width: 330,
        transform: `translateY(${bob}px) scale(${(0.6 + 0.4 * entrance) * scale}) rotate(${tilt}deg)`,
        transformOrigin: "bottom center",
        pointerEvents: "none",
      }}
    >
      {label ? (
        <div
          style={{
            position: "relative",
            background: "#F8FAFC",
            color: INK,
            borderRadius: 18,
            padding: "12px 18px",
            fontSize: 21,
            fontWeight: 700,
            lineHeight: 1.35,
            textAlign: "center",
            boxShadow: "0 10px 30px rgba(0,0,0,0.35)",
            marginBottom: 14,
            marginLeft: isRight ? 0 : 30,
            marginRight: isRight ? 30 : 0,
          }}
        >
          {label}
          <div
            style={{
              position: "absolute",
              bottom: -8,
              left: isRight ? undefined : 90,
              right: isRight ? 90 : undefined,
              width: 18,
              height: 18,
              background: "#F8FAFC",
              transform: "rotate(45deg)",
            }}
          />
        </div>
      ) : null}
      {svg}
    </div>
  );
};
