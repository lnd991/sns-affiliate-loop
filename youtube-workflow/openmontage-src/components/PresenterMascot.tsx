import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

// Deterministic presenter mascots: bob, blink, and "talk" (mouth opens and
// closes) based only on the local frame inside its Sequence, so renders are
// seek-safe and reproducible. A speech bubble shows the current point label.
// Variants: robot (default), cat, fox, penguin — rotate them across scenes
// so the same face does not wear out its welcome.

export type PresenterVariant = "robot" | "cat" | "fox" | "penguin";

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
